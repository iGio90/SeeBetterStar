# The stricter chance of ADDENDUM-1.md: made-up sessions with each session's own noise go through the sealed search.
# Usage: python3 null.py [--new FOLDER] [--data FOLDER --p1 FILE] [--sets N] [--jobs N] [--models CPT] [--out FILE]
from multiprocessing import Pool
import argparse, json, math, os, sys, time
for _n in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_n, "1")
import numpy as np
from scipy import linalg, optimize, sparse, stats
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import judge, refit

WIDE, LO, HI = judge.WIDE, 150.0, 2000.0
KINDS = ("quiet rough", "quiet smooth", "loud rough", "loud smooth", "wave", "wander 200", "wander 600", "wander 3000")


class Session:
    """One session with its real frame times and cuts; `curve` is judge.curve for any star places at those times."""

    def __init__(self, s):
        self.unit, self.name = s["unit"], s["name"]
        k, t, part, self.B = refit.base(s)
        self.y, self.t0 = s["p"][k, 0], s["t"][0]
        self.t = t - s["t"][0]
        ids, at = np.unique(part, return_inverse=True)
        self.at, self.m, n = at, len(ids), len(t)
        self.U = self.B[:, self.m:]
        self.M = sparse.csr_matrix((np.ones(n), (at, np.arange(n))), shape=(self.m, n))
        self.free = max(n - self.B.shape[1] - 2, 1)
        f = 2 * np.pi * self.t[:, None] / WIDE
        self.S, self.C = np.sin(f), np.cos(f)

    def centred(self, W, x):
        """x without its weighted mean in each stretch."""
        g = np.bincount(self.at, W, self.m)
        if x.ndim == 1:
            return x - (np.bincount(self.at, W * x, self.m) / g)[self.at]
        return x - ((self.M @ (W[:, None] * x)) / g[:, None])[self.at]

    def left(self, W, y):
        U, y = self.centred(W, self.U), self.centred(W, y)
        G = (W[:, None] * U).T @ U
        return y - U @ np.linalg.solve(G, U.T @ (W * y)), U, G

    def curve(self, y):
        W = np.ones(len(y))
        for _ in range(12):                                  # refit.robust
            e = self.left(W, y)[0]
            sc = 1.4826 * np.median(np.abs(e)) + 1e-6
            W = np.minimum(1, 3 * sc / np.maximum(np.abs(e), 1e-9))
        W = np.minimum(1, 4 * sc / np.maximum(np.abs(e), 1e-9))
        e, U, G = self.left(W, y)
        g, Wc = np.bincount(self.at, W, self.m), W[:, None]
        WS, WC = Wc * self.S, Wc * self.C
        ms, mc, us, uc = self.M @ WS, self.M @ WC, U.T @ WS, U.T @ WC
        gs, gc = np.linalg.solve(G, us), np.linalg.solve(G, uc)
        inner = lambda A, B, ma, mb, ua, gb: np.einsum("ij,ij->j", A, B) - (ma * mb / g[:, None]).sum(0) - (ua * gb).sum(0)
        ss, cc, sc2 = inner(WS, self.S, ms, ms, us, gs), inner(WC, self.C, mc, mc, uc, gc), inner(WS, self.C, ms, mc, us, gc)
        we = W * e
        sy, cy = we @ self.S, we @ self.C
        sh = (cc * sy ** 2 - 2 * sc2 * sy * cy + ss * cy ** 2) / (ss * cc - sc2 ** 2) / (we @ e)
        return self.free * np.log(1 - np.clip(sh, 0, .9999))

    def noise(self, period, smooth):
        """Rough (Ornstein-Uhlenbeck) or smooth (Matern 3/2) wandering plus frame-to-frame noise that fits this session best; offsets, drift and, with a period, the wave count as unknown (REML)."""
        X = self.B
        if period:
            X = np.c_[X, np.sin(2 * np.pi * self.t / period), np.cos(2 * np.pi * self.t / period)]
        X = np.linalg.qr(X)[0]
        e = self.y - X @ (X.T @ self.y)
        s = 1.4826 * np.median(np.abs(e)) + 1e-6
        y = self.y - e + np.clip(e, -6 * s, 6 * s)            # single lost frames do not set the noise
        d, n = np.abs(self.t[:, None] - self.t), len(y)

        def cost(v):
            x = d / math.exp(v[0]) * (3 ** .5 if smooth else 1)
            K = (1 + x * smooth) * np.exp(-x) + math.exp(v[1]) * np.eye(n)
            L = np.linalg.cholesky(K)
            A = linalg.solve_triangular(L, np.c_[X, y], lower=True, check_finite=False)
            Q, R = np.linalg.qr(A[:, :-1])
            r = A[:, -1] - Q @ (Q.T @ A[:, -1])
            v2 = r @ r / (n - X.shape[1])
            return np.log(np.diag(L)).sum() + np.log(np.abs(np.diag(R))).sum() + (n - X.shape[1]) / 2 * math.log(v2), v2
        box = ((math.log(10), math.log(5000)), (math.log(1e-7), math.log(1e3)))
        tries = [(cost(v)[0], v) for v in [(math.log(a), math.log(b)) for a in (30, 100, 300, 1000, 3000) for b in (1e-5, .003, .1, 3)]]
        best = optimize.minimize(lambda v: cost(v)[0], min(tries)[1], method="Nelder-Mead", bounds=box, options=dict(maxfev=60, xatol=.03, fatol=.05)).x
        c, v2 = cost(best)
        return dict(smooth=smooth, cost=float(c), tau=math.exp(best[0]), wander=math.sqrt(v2), white=math.sqrt(v2 * math.exp(best[1])))

    def size(self, period):
        A = np.c_[self.B, np.sin(2 * np.pi * self.t / period), np.cos(2 * np.pi * self.t / period)]
        return float(np.hypot(*refit.robust(A, self.y)[0][-2:]))

    def draw(self, rng, tau, wander, white, smooth=False, cost=None):
        d, n = np.r_[0, np.diff(self.t)], len(self.t)
        z, x = rng.standard_normal((2, n)), np.empty(n)
        x[0] = z[0, 0]
        if smooth:                                           # place and speed go on together from frame to frame
            g = 3 ** .5 / tau
            v, e = g * z[1, 0], np.exp(-g * d)
            for i in range(1, n):
                a, b, c, f = e[i] * (1 + g * d[i]), e[i] * d[i], -e[i] * g * g * d[i], e[i] * (1 - g * d[i])
                q11, q12, q22 = 1 - a * a - b * b * g * g, -a * c - b * f * g * g, g * g - c * c - f * f * g * g
                l11 = math.sqrt(max(q11, 1e-18))
                l21 = q12 / l11
                x[i], v = a * x[i - 1] + b * v + l11 * z[0, i], c * x[i - 1] + f * v + l21 * z[0, i] + math.sqrt(max(q22 - l21 * l21, 0)) * z[1, i]
        else:
            k = np.exp(-d / tau)
            for i in range(1, n):
                x[i] = k[i] * x[i - 1] + math.sqrt(1 - k[i] ** 2) * z[0, i]
        return wander * x + white * rng.standard_normal(n)


def everything(folder):
    known = refit.load() + refit.load_p1()
    if len(known) != 71:
        sys.exit(f"{len(known)} old sessions found, 71 expected: look at --data and --p1")
    if folder and not any(f.endswith(".csv") for f in os.listdir(folder)):
        sys.exit(f"no .csv file in {folder}")
    new, out = judge.load(folder) if folder else ([], [])
    if {s["unit"] for s in new} & {s["unit"] for s in known}:
        sys.exit("a new telescope carries an old unit code")
    return known + new, out


READY = {}


def prepare(a):
    """The best period of one telescope and the noise of its sessions."""
    u, ss = a
    S = [Session(s) for s in ss]
    curves = [s.curve(s.y) for s in S]
    P = float(WIDE[sum(curves).argmin()])
    gain = -float(sum(curves).min())
    return u, dict(period=P, gain=gain, **{f"{a} {b}": [s.noise(p, b == "smooth") for s in S] for a, p in (("quiet", P), ("loud", None)) for b in ("rough", "smooth")}, size=[s.size(P) for s in S],
                   check=max(float(np.abs(judge.curve((x, 0)) - c).max()) for x, c in zip(ss, curves)))


def sets(a):
    """`n` made-up versions of one telescope: is the strongest period in the window, how strong, and at which period the wave was put."""
    u, ss, fit, kind, first, n = a
    if u not in READY:
        READY.clear()
        READY[u] = [Session(s) for s in ss]
    out = []
    for i in range(first, first + n):
        rng = np.random.default_rng([i, KINDS.index(kind), ord(u[0]), int(u[1:])])
        P, tot = float(math.exp(rng.uniform(math.log(LO), math.log(HI)))), 0
        for j, (s, a) in enumerate(zip(READY[u], fit["size"])):
            if kind.startswith("wander"):
                y = s.draw(rng, float(kind.split()[1]), 3, .5)
            else:
                y = s.draw(rng, **(fit[kind][j] if kind != "wave" else min(fit["quiet rough"][j], fit["quiet smooth"][j], key=lambda f: f["cost"])))
            if kind == "wave":
                y = y + a * np.sin(2 * np.pi * (s.t / P + rng.random()))
            tot = tot + s.curve(y)
        out.append((bool(judge.shows(u, WIDE[tot.argmin()])), -float(tot.min()), P))
    return u, kind, out


def share(hit, weight=None):
    """The share of hits with one more hit and one more set than drawn, and its error."""
    w = np.ones(len(hit)) if weight is None else weight / weight.mean()
    p = (float((w * hit).sum()) + 1) / (len(hit) + 1)
    return p, float(np.std(w * hit)) / math.sqrt(len(hit))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--new")
    ap.add_argument("--data", default=refit.DATA)
    ap.add_argument("--p1", default=refit.P1FILE)
    ap.add_argument("--sets", type=int, default=10000)
    ap.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    ap.add_argument("--models", default="CPT")
    ap.add_argument("--out", default=os.path.join(HERE, "null.json"))
    a = ap.parse_args()
    refit.DATA, refit.P1FILE, a.jobs = os.path.join(a.data, ""), a.p1, min(a.jobs, 60)
    every, out = everything(a.new)
    for n, why in out:
        print(f"not counted: {n}: {why}")
    units = {}
    for s in every:
        if s["unit"][0] in a.models:
            units.setdefault(s["unit"], []).append(s)
    old, result, t0 = {u for v in judge.MODELS.values() for u in v[3]}, {}, time.time()
    with Pool(a.jobs) as pool:
        fits = dict(pool.imap_unordered(prepare, sorted(units.items(), key=lambda x: -sum(len(s["t"]) for s in x[1]))))
        print(f"noise of {len(every)} sessions fitted, {time.time() - t0:.0f} s; search agrees with judge.py within {max(f['check'] for f in fits.values()):.1e}", flush=True)
        step = 25
        jobs = [(u, units[u], fits[u], k, i, min(step, a.sets - i)) for u in sorted(units) for k in KINDS for i in range(0, a.sets, step)]
        got = {}
        for i, (u, k, v) in enumerate(pool.imap_unordered(sets, jobs, chunksize=2), 1):
            got.setdefault((u, k), []).extend(v)
            if i % max(1, len(jobs) // 20) == 0:
                print(f"  {i / len(jobs):4.0%}, {(time.time() - t0) / 60:.1f} min", file=sys.stderr, flush=True)
    one = {}
    for m in a.models:
        name, turns, tol, before = judge.MODELS[m]
        us = sorted((u for u in units if u[0] == m), key=lambda u: int(u[1:]))
        plain = judge.chance(m, tol)
        print(f"\n## {name}, within {tol:.0%}; share of made-up sets that fall into the window, in %; all periods alike {100 * plain:.2f}")
        print("unit  period shows | quiet: rough smooth | loud: rough smooth | wave: by ratio by second by hertz | wander 200    600   3000 | counts | as strong: quiet loud | quiet noise, sessions smooth")
        for u in us:
            c = [plain] + [share(np.array([x[0] for x in got[u, k]]))[0] for k in KINDS[:4]]
            hit, P = np.array([x[0] for x in got[u, "wave"]]), np.array([x[2] for x in got[u, "wave"]])
            c += [share(hit)[0], share(hit, P)[0], share(hit, 1 / P)[0]] + [share(np.array([x[0] for x in got[u, k]]))[0] for k in KINDS[5:]]
            f = fits[u]
            strong = [max(float(np.mean([x[1] >= f["gain"] for x in got[u, f"{k} {j}"]])) for j in ("rough", "smooth")) for k in ("quiet", "loud")]
            better = sum(x["cost"] < y["cost"] for x, y in zip(f["quiet smooth"], f["quiet rough"]))
            result[u] = dict(chance=max(c), shares=c, period=f["period"], shows=bool(judge.shows(u, f["period"])), old=u in old, strong=strong, fit=f)
            p = [100 * x for x in c]
            print(f"{u:4} {f['period']:7.1f} {'yes' if result[u]['shows'] else 'NO ':3}   | {p[1]:12.2f} {p[2]:6.2f} | {p[3]:11.2f} {p[4]:6.2f} | {p[5]:14.2f} {p[6]:9.2f} {p[7]:8.2f} |"
                  f" {p[8]:10.2f} {p[9]:6.2f} {p[10]:6.2f} | {100*max(c):6.2f} | {strong[0]:16.4f} {strong[1]:4.4f} | {better} of {len(f['size'])}")
        new = [u for u in us if u not in old]
        for who, sel in (("old alone", [u for u in us if u in old]), ("NEW ALONE", new), ("all together", us)):
            if sel and (new or who == "old alone"):
                h = sum(result[u]["shows"] for u in sel)
                p, p0 = judge.tail(h, [result[u]["chance"] for u in sel]), judge.tail(h, [plain] * len(sel))
                print(f"  {who:13} {h} of {len(sel)}: chance {p:.1e} = {judge.sigma(p):.2f} sigma (all periods alike {judge.sigma(p0):.2f})")
        if new:
            ok = p < judge.FIVE and 2 * sum(result[u]["shows"] for u in new) > len(new)
            print("  5 sigma " + ("REACHED here; the verdict needs judge.py under the bar too, and the lower sigma is told" if ok else "NOT reached"))
        one[m] = max(result[u]["chance"] for u in us)
        print(f"  if one cause unrelated to the gears moved all telescopes of the model alike, they count once: {judge.sigma(one[m]):.1f} sigma")
    if len(one) > 1:
        print(f"\nthe {len(one)} models, each counted once: {judge.sigma(math.prod(one.values())):.1f} sigma")
    json.dump(dict(sets=a.sets, units=result), open(a.out, "w"), indent=1)
    print(f"\n{a.sets} sets of each kind for each telescope, {(time.time() - t0) / 60:.1f} min")


if __name__ == "__main__":
    main()
