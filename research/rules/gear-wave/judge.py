# Judges newly measured telescopes by RULE.md beside it. Usage: python3 judge.py FOLDER   (FOLDER holds the .csv and .json files of the new units)
from multiprocessing import Pool
import csv, glob, json, math, os, re, sys
from datetime import datetime, timezone
import numpy as np
from scipy import stats
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import refit

WIDE = np.exp(np.linspace(math.log(150), math.log(2400), 1500))
MODELS = {"C": ("S50", (1,), .02, ("C1", "C2", "C3")), "P": ("S50 Pro", (1,), .02, ("P1", "P2", "P3", "P4")),
          "T": ("S30 family", (1, .5), .05, ("T1", "T2", "T3", "T4", "T5"))}
FIVE = float(stats.norm.sf(5))
DRAWS, WANDER = 1000, (200, 600, 3000)
gears = lambda u: refit.SID / refit.HALF[u[0]]
chance = lambda u, tol: len(MODELS[u[0]][1]) * math.log((1 + tol) / (1 - tol)) / math.log(2000 / 150)
sigma = lambda p: float(stats.norm.isf(p))


def shows(u, period, tol=None):
    return any(abs(period / (gears(u) * f) - 1) < (tol or MODELS[u[0]][2]) for f in MODELS[u[0]][1])


def load(folder):
    good, out = [], []
    for f in sorted(glob.glob(os.path.join(folder, "*.csv"))):
        n = os.path.basename(f)[:-4]
        u = n.split("_")[0]
        if not re.fullmatch(r"[CPT]\d+", u):
            sys.exit(f"{n}: no unit code")
        m = json.load(open(f[:-3] + "json"))
        r = list(csv.DictReader(open(f)))
        t = np.array([datetime.fromisoformat(x["t_utc"][:-1]).replace(tzinfo=timezone.utc).timestamp() for x in r])
        p = np.array([[float(x["dx_px"]), float(x["dy_px"])] for x in r]).reshape(-1, 2) * m["arcsec_per_px"]
        why = None
        if "mosaic" in (n + m["target"]).lower():
            why = "a mosaic by its name"
        elif len(r) < 40:
            why = "under 40 measured frames"
        elif t[-1] - t[0] < 3600:
            why = "under one hour of measured frames"
        elif len(r) < m["n_frames"] / 2:
            why = "stars matched in less than half of the frames"
        elif np.ptp(p, axis=0).max() > 2700:
            why = "a mosaic by its places: over 2,700 arcsec apart"
        s = dict(unit=u, day=n.split("_")[1], name=n, T=m["exptime_s"], t=t, p=p)
        if why is None:
            s.update(ra=float(r[0]["ra_deg"]), dec=float(r[0]["dec_deg"]), n=m["n_frames"], kept=len(r))
            used = 0
            if np.unique(refit.parts(s), return_counts=True)[1].max() >= 3:
                k, _, _, B = refit.base(s)
                used = int(k.sum())
            if used < 30 or used - B.shape[1] < 15:
                why = "too few frames left after the cuts at pauses"
        (good if why is None else out).append(s if why is None else (n, why))
    return good, out


def curve(a):
    """refit.search for all periods at once, as what is left over after each: the lower, the better the period."""
    s, axis = a
    k, t, _, B = refit.base(s)
    y, t = s["p"][k, axis], t - t[0]
    c, e, sc, _ = refit.robust(B, y)
    w = np.sqrt(np.minimum(1, 4 * sc / np.maximum(np.abs(y - B @ c), 1e-9)))
    q = np.linalg.qr(B * w[:, None])[0]
    yw = y * w
    yw = yw - q @ (q.T @ yw)
    f = 2 * np.pi * t[:, None] / WIDE
    S, C = np.sin(f) * w[:, None], np.cos(f) * w[:, None]
    S, C = S - q @ (q.T @ S), C - q @ (q.T @ C)
    ss, cc, sc2, sy, cy = (S * S).sum(0), (C * C).sum(0), (S * C).sum(0), S.T @ yw, C.T @ yw
    sh = (cc * sy ** 2 - 2 * sc2 * sy * cy + ss * cy ** 2) / (ss * cc - sc2 ** 2) / (yw @ yw)
    free = max(int(k.sum()) - B.shape[1] - 2, 1)
    return free * np.log(1 - np.clip(sh, 0, .9999))


def noise(a):
    """One telescope's sessions with wandering in place of its stars: does the strongest period fall into the window?"""
    ss, tau, seed = a
    rng, tot = np.random.default_rng(seed), 0
    for s in ss:
        k, z = np.exp(-np.r_[0, np.diff(s["t"])] / tau), rng.standard_normal(len(s["t"]))
        x = np.empty(len(z))
        x[0] = z[0]
        for i in range(1, len(z)):
            x[i] = k[i] * x[i - 1] + math.sqrt(1 - k[i] ** 2) * z[i]
        y = 3 * x + .5 * rng.standard_normal(len(z))
        tot = tot + curve((dict(s, p=np.c_[y, y]), 0))
    return shows(ss[0]["unit"], WIDE[tot.argmin()])


def tail(hits, chances):
    """Chance that at least so many telescopes show it by luck, each with its own chance."""
    d = np.array([1.0])
    for c in chances:
        d = np.convolve(d, [1 - c, c])
    return float(d[hits:].sum())


def report(who, hits, chances):
    p = tail(hits, chances)
    print(f"  {who:30} {hits} of {len(chances)} telescopes, chance {p:.1e} = {sigma(p):.1f} sigma")
    return p


def main(folder, draws=DRAWS):
    good, out = load(folder)
    for n, why in out:
        print(f"not counted: {n}: {why}")
    old = json.load(open(os.path.join(HERE, "old-telescopes.json")))["joint"]
    known = refit.load() + refit.load_p1()
    if {s["unit"] for s in good} & {s["unit"] for s in known} and not folder.endswith("-try"):
        sys.exit("a new telescope carries an old unit code")
    with Pool(min(6, os.cpu_count() or 1)) as pool:
        X, Y = pool.map(curve, [(s, 0) for s in good]), pool.map(curve, [(s, 1) for s in good])
        for k in "CPT":
            name, turns, tol, before = MODELS[k]
            units = sorted({s["unit"] for s in good if s["unit"][0] == k}, key=lambda u: int(u[1:]))
            if not units:
                continue
            print(f"\n## {name}: two motor turns {gears(k):.1f} s" + (f" or one, {gears(k)/2:.1f} s" if len(turns) > 1 else "") + f", within {tol:.0%}")
            best = {}
            for u in units:
                mine = [i for i, s in enumerate(good) if s["unit"] == u]
                best[u] = float(WIDE[sum(X[i] for i in mine).argmin()])
                dec = float(WIDE[sum(Y[i] for i in mine).argmin()])
                each = ", ".join(f"{WIDE[X[i].argmin()]:.0f}" for i in mine)
                print(f"  {u}: {len(mine)} sessions, {sum((good[i]['t'][-1]-good[i]['t'][0])/3600 for i in mine):.1f} h, strongest period {best[u]:.1f} s: "
                      f"{'shows it' if shows(u, best[u]) else 'DOES NOT show it'} | each session {each} | declination {dec:.0f} s")
            plain, c = chance(k, tol), {}
            for u in list(before) + units:
                ss, c[u], q = [s for s in good + known if s["unit"] == u], plain, []
                for tau in WANDER if draws else ():
                    q.append(float(np.mean(pool.map(noise, [(ss, tau, [j, tau, int(u[1:])]) for j in range(draws)], chunksize=8))))
                    if q[-1] > plain + 2 * math.sqrt(q[-1] * (1 - q[-1]) / draws):
                        c[u] = max(c[u], q[-1])
                print(f"  {u}: chance by luck {c[u]:.4f} (all periods alike {plain:.4f}; made-up wandering {', '.join(f'{x:.4f}' for x in q) or 'not run'})", flush=True)
            new, was = sum(shows(u, best[u]) for u in units), sum(shows(u, old[u]["best"]) for u in before)
            report("old alone", was, [c[u] for u in before])
            report("NEW ALONE", new, [c[u] for u in units])
            p = report("VERDICT, old and new", was + new, list(c.values()))
            print("  5 sigma " + ("REACHED" if p < FIVE and 2 * new > len(units) else "NOT reached"))
            for w in (.02, .03, .05):
                a, b = sum(shows(u, old[u]["best"], w) for u in before), sum(shows(u, best[u], w) for u in units)
                report(f"all periods alike, within {w:.0%}", a + b, [chance(k, w)] * len(c))


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else DRAWS)
