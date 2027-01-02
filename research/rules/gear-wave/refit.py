# The paper's sessions measured again: a new stretch begins at a pause (a dither), never at a fast step of the star.
# Prints the tables of the paper; writes refit.json beside itself for figures.py and check_paper.py.
from multiprocessing import Pool
import csv, glob, json, math, os, sys
from collections import defaultdict
from datetime import datetime, timezone
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = "/workspace/refs/seestar/paper-2026-12-31/data/"
P1FILE = "/workspace/refs/seestar/library-sep-oct-2026/shifts.json"
SID = 86164.1
HALF = {"C": 144, "P": 89, "T": 54}            # two motor turns fit so many times into one turn of the RA axis
GRID = np.exp(np.linspace(math.log(150), math.log(2000), 700))
FINE = np.linspace(.92, 1.08, 641)             # 0.025 % steps around two motor turns
PAUSE = 4.0                                    # seconds a gap is longer than usual


def load():
    out = []
    for f in sorted(glob.glob(DATA + "[CPT][1-5]_*.csv")):
        m = json.load(open(f[:-3] + "json"))
        r = list(csv.DictReader(open(f)))
        t = np.array([datetime.fromisoformat(x["t_utc"][:-1]).replace(tzinfo=timezone.utc).timestamp() for x in r])
        p = np.array([[float(x["dx_px"]), float(x["dy_px"])] for x in r]) * m["arcsec_per_px"]
        n = os.path.basename(f)
        out.append(dict(unit=n[:2], day=n[3:16], name=n[:-4], T=m["exptime_s"], t=t, p=p, ra=float(r[0]["ra_deg"]),
                        dec=float(r[0]["dec_deg"]), n=m["n_frames"], kept=m["n_kept"], minutes=m["minutes"], fit=m["fit"]))
    return out


def load_p1():
    out = []
    for k, rows in json.load(open(P1FILE)).items():
        target, day = k.split("|")
        rows = [r for r in rows if r[6]]
        if target == "IC 1848" or len(rows) < 40:
            continue
        t = np.array([datetime.fromisoformat(r[0]).replace(tzinfo=timezone.utc).timestamp() + r[1] / 2 for r in rows])
        p = np.array([[r[6][0], r[6][1]] for r in rows]) * 2.25
        o = np.argsort(t)
        out.append(dict(unit="P1", day=day.replace("-", ""), name=k, T=rows[0][1], t=t[o], p=p[o], ra=rows[0][2], dec=rows[0][3],
                        n=len(rows), kept=len(rows), minutes=round((t.max() - t.min()) / 60), fit=[]))
    return out


def parts(s):
    d = np.diff(s["t"])
    cut = d > np.median(d) + PAUSE
    if s["unit"] == "P1":                      # its frames do not follow each other evenly; its wave is slow
        m = np.diff(s["p"], axis=0)
        cut = (np.abs(m - np.median(m / d[:, None], axis=0) * d[:, None]) > 9).any(1) | (d > 1.9 * np.median(d))
    return np.r_[0, np.cumsum(cut)]


def bends(t):
    return max(1, min(5, int((t[-1] - t[0]) / 2400)))


def base(s, least=3):
    part = parts(s)
    ids, n = np.unique(part, return_counts=True)
    k = np.isin(part, ids[n >= least])
    t, part = s["t"][k], part[k]
    u = (t - t.mean()) / 3600
    B = np.column_stack([(part == a).astype(float) for a in np.unique(part)] + [u ** i for i in range(1, bends(t) + 1)])
    return k, t, part, B


def robust(A, y, rounds=12):
    w = np.ones(len(y))
    for _ in range(rounds):
        c = np.linalg.lstsq(A * w[:, None], y * w, rcond=None)[0]
        e = y - A @ c
        s = 1.4826 * np.median(np.abs(e)) + 1e-6
        w = np.sqrt(np.minimum(1, 3 * s / np.maximum(np.abs(e), 1e-9)))
    return c, e, s, w


def smooth(T, P):
    return np.sinc(T / P)


def cols(t, P, T=0.0):
    """Sine and cosine of the long and the short wave, each as a frame of T seconds shows it."""
    return np.column_stack([f(2 * np.pi * t / q) * (smooth(T, q) if T else 1) for q in (P, P / 2) for f in (np.sin, np.cos)])


def angle(s, t):
    """Turn of the RA axis in degrees: sidereal angle less right ascension; the site is a constant left out."""
    d = t / 86400 + 2440587.5 - 2451545.0
    return 280.46061837 + 360.98564736629 * d - s["ra"]


def place(s, P, axis=0, keep=None):
    """Long and short wave from the star places, with an offset per stretch and a slow drift."""
    k, t, part, B = base(s)
    y = s["p"][k, axis]
    if keep is not None:
        g = keep(t)
        t, y, part = t[g], y[g], part[g]
        u = (t - t.mean()) / 3600
        B = np.column_stack([(part == a).astype(float) for a in np.unique(part)] + [u ** i for i in range(1, bends(t) + 1)])
    t0 = s["t"][0]
    c, e, sc, w = robust(np.c_[B, cols(t - t0, P, s["T"])], y)
    return c[-4:], sc


def steps(s, P, axis=0, keep=None):
    """The same wave from the moves between neighbouring frames only: no offsets, no dither rule but the pause."""
    t, y = s["t"], s["p"][:, axis]
    ok = np.diff(parts(s)) == 0
    a, b = np.flatnonzero(ok), np.flatnonzero(ok) + 1
    if keep is not None:
        g = keep(t[a])
        a, b = a[g], b[g]
    t0 = t[0]
    u = (t - t.mean()) / 3600
    D = np.column_stack([u[b] ** i - u[a] ** i for i in range(1, bends(t) + 1)])
    c, e, sc, w = robust(np.c_[D, cols(t[b] - t0, P, s["T"]) - cols(t[a] - t0, P, s["T"])], y[b] - y[a])
    return c[-4:], sc


def size(c):
    return float(np.hypot(c[0], c[1])), float(np.hypot(c[2], c[3]))


def jack(s, P, how, K=8):
    """Error of both sizes: leave out one of K pieces of the session at a time."""
    lo, hi = s["t"][0], s["t"][-1] + 1
    v = []
    for i in range(K):
        a, b = lo + (hi - lo) * i / K, lo + (hi - lo) * (i + 1) / K
        v.append(how(s, P, keep=lambda t: (t < a) | (t >= b))[0][:4])
    v = np.array(v)
    z = np.array([size(c) for c in v])
    return np.sqrt((K - 1) / K * ((z - z.mean(0)) ** 2).sum(0))


def search(s, axis=0, periods=GRID):
    """The open search of seestar_wave.py with stretches cut at pauses; the share each period explains."""
    k, t, part, B = base(s)
    y = s["p"][k, axis]
    t = t - t[0]
    c, e, sc, w = robust(B, y)
    e2 = y - B @ c
    w = np.sqrt(np.minimum(1, 4 * sc / np.maximum(np.abs(e2), 1e-9)))
    q = np.linalg.qr(B * w[:, None])[0]
    yw = y * w
    yw = yw - q @ (q.T @ yw)
    tot, sh, sz = yw @ yw, [], []
    for P in periods:
        W = np.column_stack([np.sin(2 * np.pi * t / P), np.cos(2 * np.pi * t / P)]) * w[:, None]
        W = W - q @ (q.T @ W)
        b = np.linalg.lstsq(W, yw, rcond=None)[0]
        sh.append(1 - ((yw - W @ b) ** 2).sum() / tot)
        sz.append(np.hypot(*b))
    return np.array(sh), np.array(sz), int(k.sum())


def best(sh, sz, periods=GRID):
    pk = [i for i in range(1, len(sh) - 1) if sh[i] >= sh[i - 1] and sh[i] > sh[i + 1]]
    i = max(pk, key=lambda i: sh[i])
    fine = np.array([sh[i - 1], sh[i], sh[i + 1]])
    d = .5 * (fine[0] - fine[2]) / (fine[0] - 2 * fine[1] + fine[2])
    return float(math.exp(math.log(periods[i]) + d * math.log(periods[1] / periods[0]))), float(sz[i]), float(sh[i])


def trail(c, P, T):
    """Largest less smallest place within T seconds, for 720 starts over the wave."""
    s = np.linspace(0, P, 720, endpoint=False)[:, None] + np.linspace(0, T, 41)[None]
    w = sum(c[2 * i] * np.sin(2 * np.pi * s / q) + c[2 * i + 1] * np.cos(2 * np.pi * s / q) for i, q in enumerate((P, P / 2)))
    return np.ptp(w, axis=1)


def length(L, F=5.0):
    """Length at half the peak of a round star F wide at half its peak, drawn out evenly by L."""
    g = F / (2 * math.sqrt(math.log(2)))        # sigma of the star times the root of 2
    prof = lambda x: math.erf((x + L / 2) / g) - math.erf((x - L / 2) / g)
    if L < 1e-6:
        return F
    lo, hi = 0.0, L + 3 * F
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if prof(m) > prof(0) / 2 else (lo, m)
    return 2 * lo


def measure(s):
    N = HALF[s["unit"][0]]
    Pg = SID / N
    sh, sz, used = search(s)
    per, amp, share = best(sh, sz)
    near = np.linspace(.98, 1.02, 41) * Pg
    P = float(near[search(s, periods=near)[0].argmax()])      # the session's own period, at most 2 % from the gears
    c, d, g = place(s, P)[0], steps(s, P)[0], place(s, Pg)[0]
    wide = np.exp(np.linspace(math.log(150), math.log(2400), 1500))
    w = search(s, periods=wide)[0]
    B = base(s)[3]
    free = max(used - B.shape[1] - 2, 1)
    cost = lambda share: (free * np.log(1 - np.clip(share, 0, .9999))).tolist()
    curve, fine = cost(w), cost(search(s, periods=FINE * Pg)[0])
    return s["name"], dict(per=per, amp=amp, share=share, used=used, P=P, c=c, d=d, g=g, ec=jack(s, P, place), ed=jack(s, P, steps),
                           fine=fine, dy=size(place(s, P, axis=1)[0])[0], curve=curve)


def main():
    S = load() + load_p1()
    out = []
    S.sort(key=lambda s: -len(s["t"]))
    with Pool(min(6, os.cpu_count() or 1)) as pool:
        M = dict(pool.imap_unordered(measure, S))
    S.sort(key=lambda s: ("CPT".index(s["unit"][0]), s["unit"], s["day"], s["name"]))
    print("# every session: strongest period of the open search (150 to 2,000 s), then sizes at two and one motor turns, the session's own period within 2 % of the gears")
    print("# size on the axis = size on the sky / cos(dec); 'steps' uses only moves between neighbouring frames; +- leaves out 1/8 at a time")
    print("unit day           frames used |  period  sky size share | long: places      steps      | short: places     steps     | on the axis: places steps | phase")
    for s in S:
        N = HALF[s["unit"][0]]
        m = M[s["name"]]
        P, per, amp, share, used, c, d, g, ec, ed, dy = (m[x] for x in ("P", "per", "amp", "share", "used", "c", "d", "g", "ec", "ed", "dy"))
        a, b = size(c), size(d)
        cd = math.cos(math.radians(s["dec"]))
        h = N * angle(s, s["t"][0])
        ph = (math.degrees(math.atan2(g[1], g[0])) - h) % 360    # place of the long wave against the sidereal angle
        r = dict(unit=s["unit"], day=s["day"], name=s["name"], T=s["T"], dec=s["dec"], frames=s["n"], kept=s["kept"], used=used,
                 minutes=s["minutes"], period=per, period_size=amp, share=share, long=a[0], long_steps=b[0], long_err=float(ec[0]),
                 long_steps_err=float(ed[0]), short=a[1], short_steps=b[1], short_err=float(ec[1]), cosdec=cd, phase=ph, own_period=P, coef=list(map(float, c)), dec_long=dy)
        out.append(r)
        print(f"{s['unit']} {s['day']:14}{s['kept']:5}{used:6} | {per:7.1f}  {amp:5.1f}   {share:4.2f} | {a[0]:5.1f} +-{ec[0]:4.1f}  {b[0]:5.1f} +-{ed[0]:4.1f} |"
              f" {a[1]:5.1f} +-{ec[1]:4.1f}  {b[1]:5.1f} +-{ed[1]:4.1f} | {a[0]/cd:5.1f} {b[0]/cd:5.1f} | {ph:4.0f}")
    json.dump(out, open(os.path.join(HERE, "refit.json"), "w"), indent=1)

    print("\n# per telescope: long wave on the axis, mean, scatter between sessions, error of the mean; second way beside it")
    U = defaultdict(list)
    for r in out:
        U[r["unit"]].append(r)
        if r["unit"] == "P2":
            U["P2 Nov" if r["day"] < "202612" else "P2 Dec"].append(r)
    for u in sorted(U):
        v = np.array([r["long"] / r["cosdec"] for r in U[u]])
        w = np.array([r["long_steps"] / r["cosdec"] for r in U[u]])
        x = np.array([r["short"] / r["cosdec"] for r in U[u]])
        sd = v.std(ddof=1) if len(v) > 1 else float("nan")
        print(f"{u:7} n {len(v):2} | places {v.min():5.1f} to {v.max():5.1f}, mean {v.mean():5.1f}, scatter {sd:4.1f}, error {sd/len(v)**.5:4.1f}"
              f" | steps {w.min():5.1f} to {w.max():5.1f}, mean {w.mean():5.1f} | short {x.min():4.1f} to {x.max():4.1f}, mean {x.mean():4.1f}")

    print("\n# strongest period against the gears: how many sessions lie near two or one motor turns")
    for fam, us in (("S50", ("C1", "C2", "C3")), ("P2", ("P2",)), ("P1", ("P1",)), ("P3", ("P3",)), ("P4", ("P4",)), ("S30 family", ("T1", "T2", "T3", "T4", "T5"))):
        P2 = SID / HALF[us[0][0]]
        R = [r for r in out if r["unit"] in us]
        p = np.array([r["period"] for r in R])
        for tol in (.02, .05):
            two, one = (abs(p / P2 - 1) < tol).sum(), (abs(p / (P2 / 2) - 1) < tol).sum()
            chance = (math.log((1 + tol) / (1 - tol))) / math.log(2000 / 150)
            print(f"{fam:10} n {len(p):2} | within {tol:.0%}: two turns {two:2}, one turn {one:2} | chance of one session, all periods alike: {chance:.3f} a target | {p.min():.1f} to {p.max():.1f}")

    print("\n# one period for all sessions of a group: each session its own size, place, offsets and drift")
    groups = {"C1": ["C1"], "C2": ["C2"], "C3": ["C3"], "S50, all": ["C1", "C2", "C3"], "P1": ["P1"], "P2": ["P2"], "P3": ["P3"], "P4": ["P4"], "T1": ["T1"],
              "T2": ["T2"], "T3": ["T3"], "T4": ["T4"], "T5": ["T5"], "S30 family": ["T1", "T2", "T3", "T4", "T5"]}
    wide = np.exp(np.linspace(math.log(150), math.log(2400), 1500))
    rng = np.random.default_rng(1)
    joint = {}
    for g, us in groups.items():
        names = [s["name"] for s in S if s["unit"] in us]
        P2 = SID / HALF[us[0][0]]
        tot = np.array([M[n]["curve"] for n in names]).sum(0)
        F = np.array([M[n]["fine"] for n in names])
        near = P2 * FINE[F.sum(0).argmin()]
        err = float(np.std([P2 * FINE[F[rng.integers(0, len(F), len(F))].sum(0).argmin()] for _ in range(1000)])) if len(F) > 2 else None
        i = tot.argmin()
        joint[g] = dict(best=float(wide[i]), near=float(near), err=err, n=len(F), gears=P2)
        print(f"{g:10} n {len(F):2} | best anywhere from 150 to 2,400 s {wide[i]:7.1f} | near two turns {near:7.1f} +- {err or float('nan'):4.1f} s, gears {P2:7.1f}"
              f" | gain of fit there {-F.sum(0).min():6.0f}, at one turn {-tot[abs(wide / (P2 / 2) - 1) < .05].min():6.0f}")

    print("\n# drag by the wave alone while the shutter is open, arcsec on the sky: middle value and worst tenth from; length at half peak of a round 5 arcsec star")
    drag = {}
    for u in ("C1", "C2", "C3", "P1", "P2 Nov", "P2 Dec", "P2", "P3", "P4", "T1", "T2", "T3", "T4", "T5"):
        for T in (10, 20, 30, 60, 120):
            v = np.concatenate([trail(r["coef"], r["own_period"], T) for r in U[u]])
            q = np.percentile(v, [50, 90])
            each = [np.median(trail(r["coef"], r["own_period"], T)) for r in U[u]]
            drag[f"{u} {T}"] = [float(q[0]), float(q[1]), length(q[0]) / 5, length(q[1]) / 5]
            print(f"{u:7}{len(U[u]):3} {T:4} s | {q[0]:5.1f} {q[1]:5.1f} | middle value by session {min(each):5.1f} to {max(each):5.1f} | long/wide {length(q[0])/5:4.2f} {length(q[1])/5:4.2f}")
    json.dump(dict(sessions=out, joint=joint, drag=drag), open(os.path.join(HERE, "refit.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
