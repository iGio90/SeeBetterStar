# /// script
# requires-python = ">=3.9"
# dependencies = ["numpy", "scipy"]
# ///
"""Measures how a Seestar's stars wander from picture to picture, from single FITS frames you already have.

    python seestar_wave.py FOLDER [--out RESULTS] [--jobs N]

It searches FOLDER and everything below it, only reads your pictures, and writes small text files to RESULTS
(default: seestar-wave-results, where you start it).
The results are private: they hold clock times, sky positions and target names, and these can tell where your
telescope stood. They stay on your computer. Do not post or send them.
Stop it whenever you like and start it again with the same --out: finished sessions are not measured twice.

Needs Python 3.9 or newer with numpy and scipy:  python -m pip install numpy scipy
"""
import argparse, csv, json, math, os, re, sys, time
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta

for _name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_name, "1")
try:
    import numpy as np
    from scipy import ndimage
    from scipy.spatial import cKDTree
except ImportError:
    sys.exit("numpy and scipy are missing. Run:  python -m pip install numpy scipy")

VERSION = "1"
BAND = 1440            # rows read from the middle of a tall picture; enough stars, and much less to read
LEAST_FRAMES, LEAST_MINUTES, LONGEST = 40, 60, 60.5
PAUSE = 45 * 60        # seconds without a picture after which a new session begins
MATCHED, RMS = 20, 0.7


# --- reading ---------------------------------------------------------------------------------------------------

def header(path):
    """The header's values as text, and where the picture data begin."""
    found, start = {}, 0
    with open(path, "rb") as file:
        for _ in range(40):
            block = file.read(2880)
            if len(block) < 2880:
                raise ValueError("no whole header")
            start += 2880
            for i in range(0, 2880, 80):
                card = block[i:i + 80].decode("latin1")
                key = card[:8].strip()
                if key == "END":
                    return found, start
                if card[8:10] == "= ":
                    text = card[10:].strip()
                    found[key] = text[1:].split("'")[0].strip() if text.startswith("'") else text.split("/")[0].strip()
    raise ValueError("no end of the header")


def look(path):
    """What is needed of one file's header, or the reason why it is left out."""
    try:
        h, start = header(path)
        if "seestar" not in (h.get("CREATOR", "") + h.get("INSTRUME", "") + h.get("TELESCOP", "")).lower():
            return path, "not from a Seestar"
        if h.get("IMAGETYP", "Light").lower() not in ("light", "light frame"):
            return path, "not a light frame"
        if h.get("NAXIS") != "2" or h.get("BITPIX") != "16":
            return path, "a stack or a processed picture"
        if h.get("EQMODE") not in ("1", "T"):
            return path, "not in EQ mode"
        seconds = float(h.get("EXPTIME") or h["EXPOSURE"])
        if seconds > LONGEST:
            return path, "exposure over 60 s"
        begun = datetime.fromisoformat(h["DATE-OBS"][:26].rstrip("Z"))
        return path, {
            "path": path, "start": start, "w": int(h["NAXIS1"]), "h": int(h["NAXIS2"]), "zero": float(h.get("BZERO", 0)),
            "seconds": seconds, "mid": begun + timedelta(seconds=seconds / 2), "ra": float(h["RA"]), "dec": float(h["DEC"]),
            "model": re.sub(r"\s+", " ", h.get("CREATOR", "")).strip(), "firmware": h.get("PROGRAM", ""),
            "unit": h.get("TELESCOP", "") + "|" + h.get("CREATOR", ""), "target": h.get("OBJECT", ""),
            "filter": h.get("FILTER", ""), "temp": h.get("CCD-TEMP", ""),
            "scale": 206.265 * float(h["XPIXSZ"]) / float(h["FOCALLEN"]),
        }
    except (OSError, ValueError, KeyError, ZeroDivisionError) as error:
        return path, f"cannot be read ({type(error).__name__})"


def stars(frame):
    """Places of up to 400 stars in full pixels, counted from the middle of the picture."""
    try:
        w, h = frame["w"], frame["h"]
        rows = BAND if h > 2 * BAND else h - h % 2
        first = (h - rows) // 2 // 2 * 2
        with open(frame["path"], "rb") as file:
            file.seek(frame["start"] + first * w * 2)
            raw = file.read(rows * w * 2)
        a = np.frombuffer(raw, ">i2").reshape(rows, w).astype(np.float32) + frame["zero"]
        w -= w % 2
        a = (a[::2, :w:2] + a[1::2, :w:2] + a[::2, 1:w:2] + a[1::2, 1:w:2]) / 4
        coarse = ndimage.median_filter(a[8::16, 8::16], 9)
        sky = ndimage.zoom(coarse, 16, order=1)[:a.shape[0], :a.shape[1]]
        sky = np.pad(sky, ((0, a.shape[0] - sky.shape[0]), (0, a.shape[1] - sky.shape[1])), "edge")
        a = a - sky
        s = ndimage.gaussian_filter(a, 1.2)
        part = s[::4, ::4]
        noise = 1.4826 * np.median(np.abs(part - np.median(part)))
        peak = (s == ndimage.maximum_filter(s, 9)) & (s > 6 * noise)
        peak[:10] = peak[-10:] = False
        peak[:, :10] = peak[:, -10:] = False
        ys, xs = np.nonzero(peak)
        order = np.argsort(-s[ys, xs])[:500]
        gy, gx = np.mgrid[-4:5, -4:5]
        out = []
        for y, x in zip(ys[order], xs[order]):
            c = a[y - 4:y + 5, x - 4:x + 5]
            if c.max() > 14000:
                continue
            cx = cy = 0.0
            for _ in range(5):
                g = np.exp(-((gx - cx) ** 2 + (gy - cy) ** 2) / 8) * np.clip(c, 0, None)
                total = g.sum()
                if total <= 0:
                    break
                cx += 1.6 * ((g * gx).sum() / total - cx)
                cy += 1.6 * ((g * gy).sum() / total - cy)
            if abs(cx) < 3 and abs(cy) < 3:
                out.append((2 * (x + cx) + 0.5 - w / 2, 2 * (y + cy) + 0.5 + first - h / 2))
            if len(out) == 400:
                break
        return out
    except (OSError, ValueError, MemoryError):
        return []


# --- matching --------------------------------------------------------------------------------------------------

def match(ref, p):
    """Shift and rotation that bring the reference's stars onto this picture's; None without a good match."""
    a, b = ref[:120], p[:120]
    d = (b[:, None] - a[None]).reshape(-1, 2)
    d = d[(np.abs(d) < 900).all(1)]
    votes, ex, ey = np.histogram2d(d[:, 0], d[:, 1], bins=[np.arange(-900, 901, 6)] * 2)
    votes = ndimage.uniform_filter(votes, 2) * 4
    k = np.unravel_index(votes.argmax(), votes.shape)
    if votes.max() < 10:
        return None
    turn, move, tree = np.eye(2), np.array([ex[k[0]], ey[k[1]]]), cKDTree(p)
    for reach in (10, 6, 3, 2):
        far, j = tree.query(ref @ turn.T + move)
        ok = far < reach
        if ok.sum() < 8:
            return None
        r, q = ref[ok], p[j[ok]]
        rm, qm = r.mean(0), q.mean(0)
        u, _, v = np.linalg.svd((r - rm).T @ (q - qm))
        turn = (u @ np.diag([1, np.sign(np.linalg.det(u @ v))]) @ v).T
        move = qm - turn @ rm
    far, j = tree.query(ref @ turn.T + move)
    ok = far < 2
    if ok.sum() < MATCHED:
        return None
    rms = float(np.sqrt((far[ok] ** 2).mean()))
    if rms >= RMS:
        return None
    return float(move[0]), float(move[1]), math.degrees(math.atan2(turn[1, 0], turn[0, 0])), int(ok.sum()), rms


# --- the wave --------------------------------------------------------------------------------------------------

def waves(t, place, dec):
    """The three best separate periods for each axis, with a free offset after each dither and a slow drift."""
    step, moved = np.diff(t), np.diff(place, axis=0)
    usual = np.median(moved / step[:, None], axis=0)
    jump = (np.abs(moved - usual * step[:, None]) > 9).any(1) | (step > 1.9 * np.median(step))
    part = np.r_[0, np.cumsum(jump)]
    keep = np.isin(part, [k for k, n in Counter(part.tolist()).items() if n >= 3])
    t, place, part = t[keep], place[keep], part[keep]
    if len(t) < 30:
        return []
    u = (t - t.mean()) / 3600
    bends = max(1, min(5, int((t[-1] - t[0]) / 2400)))
    base = np.column_stack([(part == k).astype(float) for k in np.unique(part)] + [u ** i for i in range(1, bends + 1)])
    if len(t) - base.shape[1] < 15:
        return []
    periods, found = np.exp(np.linspace(math.log(150), math.log(2000), 700)), []
    for axis, name in enumerate("xy"):
        y, weight = place[:, axis], np.ones(len(t))
        for _ in range(8):
            fit = np.linalg.lstsq(base * weight[:, None], y * weight, rcond=None)[0]
            left = y - base @ fit
            s = 1.4826 * np.median(np.abs(left)) + 1e-6
            weight = np.sqrt(np.minimum(1, 4 * s / np.maximum(np.abs(left), 1e-9)))
        q = np.linalg.qr(base * weight[:, None])[0]
        yw = y * weight
        yw = yw - q @ (q.T @ yw)
        whole, share, size = float(yw @ yw), [], []
        for p in periods:
            w = np.column_stack([np.sin(2 * np.pi * t / p), np.cos(2 * np.pi * t / p)]) * weight[:, None]
            w = w - q @ (q.T @ w)
            b = np.linalg.lstsq(w, yw, rcond=None)[0]
            share.append(1 - float(((yw - w @ b) ** 2).sum()) / whole)
            size.append(float(np.hypot(*b)))
        share = np.array(share)
        peaks = [i for i in range(1, len(share) - 1) if share[i] >= share[i - 1] and share[i] > share[i + 1]]
        for i in sorted(peaks, key=lambda i: -share[i])[:3]:
            found.append({"axis": name, "period_s": round(float(periods[i]), 1), "amplitude_arcsec": round(size[i], 2),
                          "amplitude_over_cos_dec": round(size[i] / max(math.cos(math.radians(dec)), 0.1), 2),
                          "variance_explained": round(float(share[i]), 3), "scatter_arcsec": round(float(s), 2)})
    return found


# --- the run ---------------------------------------------------------------------------------------------------

def sessions_of(frames):
    """Groups frames by telescope, target, exposure and filter, and cuts at long pauses."""
    groups = defaultdict(dict)
    for f in frames:
        groups[f["unit"], f["target"], f["seconds"], f["filter"], f["w"], f["h"]].setdefault(f["mid"], f)  # copies count once
    for key in sorted(groups):
        rows, run = sorted(groups[key].values(), key=lambda f: f["mid"]), []
        for f in rows + [None]:
            if run and (f is None or (f["mid"] - run[-1]["mid"]).total_seconds() > PAUSE
                        or math.hypot(f["ra"] - run[0]["ra"], f["dec"] - run[0]["dec"]) > 1):
                yield run
                run = []
            if f is not None:
                run.append(f)


def measure(run, pool, tell):
    """Rows for one session's CSV, and the places used for the fit."""
    found = []
    for i, s in enumerate(pool.map(stars, run, chunksize=4), 1):
        found.append(np.array(s).reshape(-1, 2))
        if i % 10 == 0 or i == len(run):
            tell(i)
    third = range(len(run) // 4, max(len(run) // 4 + 1, 3 * len(run) // 4))
    ref = found[max(third, key=lambda i: len(found[i]))]
    rows, t, place = [], [], []
    for f, p in zip(run, found):
        m = match(ref, p) if len(p) >= MATCHED <= len(ref) else None
        if m:
            rows.append([f["mid"].isoformat(timespec="milliseconds") + "Z", f["seconds"], round(f["ra"], 4), round(f["dec"], 4),
                         round(m[0], 3), round(m[1], 3), round(m[2], 5), m[3], round(m[4], 3), f["temp"]])
            t.append((f["mid"] - run[0]["mid"]).total_seconds())
            place.append((m[0] * f["scale"], m[1] * f["scale"]))
    return rows, np.array(t), np.array(place)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folder", help="the folder with your Seestar pictures, for example D:\\Seestar")
    parser.add_argument("--out", default="seestar-wave-results", help="where the results go")
    parser.add_argument("--jobs", type=int, default=max(1, min(16, (os.cpu_count() or 2) - 1)), help="how many pictures at once")
    a = parser.parse_args()
    if not os.path.isdir(a.folder):
        sys.exit(f"There is no folder {a.folder}")
    os.makedirs(a.out, exist_ok=True)

    print("1/3 Searching for pictures ...", flush=True)
    paths = [os.path.join(d, n) for d, _, names in os.walk(a.folder) for n in names
             if n.lower().endswith((".fit", ".fits")) and not n.startswith((".", "Stacked", "DSO_Stacked")) and "mosaic" not in n.lower()]
    frames, out = [], Counter()
    with ThreadPoolExecutor(8) as threads:
        for i, (_, got) in enumerate(threads.map(look, paths), 1):
            frames.append(got) if isinstance(got, dict) else out.update([got])
            if i % 500 == 0:
                print(f"\r    {i} of {len(paths)} looked at", end="", flush=True)
    print(f"\r    {len(paths)} files, {len(frames)} usable single pictures")
    for why, n in out.most_common():
        print(f"    left out: {n} {why}")

    units, runs, short = {}, [], 0
    for run in sessions_of(frames):
        if len(run) < LEAST_FRAMES or (run[-1]["mid"] - run[0]["mid"]).total_seconds() < LEAST_MINUTES * 60:
            short += 1
            continue
        units.setdefault(run[0]["unit"], f"unit{len(units) + 1}")
        runs.append(run)
    print(f"    {len(runs)} sessions of an hour or more, from {len(units)} telescope(s); {short} shorter ones left out")
    if not runs:
        sys.exit("Nothing to measure: it needs an hour or more on one target in EQ mode, with single pictures saved.")

    print("2/3 Measuring", flush=True)
    results, total, done, begun = [], sum(map(len, runs)), 0, time.time()
    with ProcessPoolExecutor(a.jobs) as pool:
        for number, run in enumerate(runs, 1):
            first, unit = run[0], units[run[0]["unit"]]
            label = re.sub(r"[^A-Za-z0-9]+", "-", first["target"]).strip("-") or "target"
            name = f"{unit}_{first['mid']:%Y%m%d-%H%M}_{label}_{first['seconds']:g}s"
            kept = os.path.join(a.out, name + ".json")
            old = None
            if os.path.exists(kept):
                with open(kept, encoding="utf-8") as file:
                    old = json.load(file)
            if old and old.get("version") == VERSION and old["n_frames"] == len(run):
                results.append(old)
            else:
                def tell(i):
                    seen = done + i
                    left = (time.time() - begun) / max(seen, 1) * (total - seen) / 60
                    print(f"\r    session {number} of {len(runs)}: {i} of {len(run)} pictures, about {left:.0f} min left   ",
                          end="", flush=True)
                rows, t, place = measure(run, pool, tell)
                with open(os.path.join(a.out, name + ".csv"), "w", newline="", encoding="utf-8") as file:
                    out_csv = csv.writer(file)
                    out_csv.writerow("t_utc exptime_s ra_deg dec_deg dx_px dy_px rot_deg n_stars rms_px temp_c".split())
                    out_csv.writerows(rows)
                result = {
                    "version": VERSION, "file": name + ".csv", "unit": unit, "model": first["model"], "firmware": first["firmware"],
                    "arcsec_per_px": round(first["scale"], 4), "target": first["target"], "filter": first["filter"],
                    "dec_deg": round(first["dec"], 2), "exptime_s": first["seconds"], "n_frames": len(run), "n_kept": len(rows),
                    "minutes": round((run[-1]["mid"] - run[0]["mid"]).total_seconds() / 60),
                    "fit": waves(t, place, first["dec"]) if len(rows) >= 30 else [],
                }
                with open(kept + ".part", "w", encoding="utf-8") as file:
                    json.dump(result, file, indent=1)
                os.replace(kept + ".part", kept)
                results.append(result)
            done += len(run)
    print(f"\r    {total} pictures in {(time.time() - begun) / 60:.1f} minutes" + " " * 40)

    print("3/3 Results: the strongest wave of each session and axis\n")
    print(f"{'telescope':34} {'target':16} {'min':>4} {'kept':>9}  {'x: period  size  share':24} {'y: period  size  share':24}")
    for r in results:
        best = {}
        for f in r["fit"]:
            best.setdefault(f["axis"], f)
        cells = [f"{best[k]['period_s']:7.0f} s {best[k]['amplitude_arcsec']:5.1f}\" {best[k]['variance_explained']:5.0%}"
                 if k in best else "too few" for k in "xy"]
        kept = f"{r['n_kept']}/{r['n_frames']}"
        print(f"{(r['unit'] + ' ' + r['model'])[:34]:34} {r['target'][:16]:16} {r['minutes']:4} {kept:>9}  {cells[0]:24} {cells[1]:24}")
    with open(os.path.join(a.out, "summary.json"), "w", encoding="utf-8") as file:
        json.dump(results, file, indent=1)
    print("\nDone. Your results are private: they hold clock times, sky positions and target names. Keep them on your computer.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\nStopped. Start it again with the same --out to go on.")
