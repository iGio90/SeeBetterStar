# Can the wave be foretold? Starting point from the first 35 minutes, size from the telescope's OTHER sessions, then the rest of the session.
# Score: rms of the move from frame to frame inside a stretch, slow drift (middle rate) taken out before and after alike.
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import refit as R
LEARN = 2100

def wave(s, t, L, sh, ph):
    a = math.radians(R.HALF[s["unit"][0]] * 1.0) * R.angle(s, t)
    return math.cos(math.radians(s["dec"])) * (L * np.sin(a + ph) + (sh * np.exp(2j * (a + ph))).imag)

def score(d, dt):
    e = d - np.median(d / dt) * dt
    return math.sqrt((np.clip(e, -40, 40) ** 2).mean())

S = R.load() + R.load_p1()
for s in S:
    c = R.place(s, R.SID / R.HALF[s["unit"][0]])[0] / math.cos(math.radians(s["dec"]))
    z, y = complex(c[0], c[1]), complex(c[2], c[3])
    s["L"], s["sh"] = abs(z), y * (z.conjugate() / abs(z)) ** 2
print("# unit session: pairs, move from frame to frame before and after, less by; share of other starting points that do better")
out = {}
G = np.radians(np.arange(0, 360, 2))
for s in S:
    o = [q for q in S if q["unit"] == s["unit"] and q is not s]
    if not o:
        continue
    t, y = s["t"], s["p"][:, 0]
    a = np.flatnonzero(np.diff(R.parts(s)) == 0)
    d, dt, late = y[a + 1] - y[a], t[a + 1] - t[a], t[a] - t[0] > LEARN
    if (~late).sum() < 8 or late.sum() < 10:
        print(s["unit"], s["day"], "too few pairs", (~late).sum(), late.sum()); continue
    L, sh = np.median([q["L"] for q in o]), np.mean([q["sh"] for q in o])
    m = [wave(s, t[a + 1], L, sh, g) - wave(s, t[a], L, sh, g) for g in G]
    k = int(np.argmin([np.abs(d[~late] - w[~late] - np.median((d - w)[~late] / dt[~late]) * dt[~late]).sum() for w in m]))
    raw, all_ = score(d[late], dt[late]), np.array([score((d - w)[late], dt[late]) for w in m])
    gain, better = 1 - all_[k] / raw, (all_ < all_[k]).mean()
    out.setdefault(s["unit"], []).append((gain, better))
    print(f"{s['unit']} {s['day']:14} {late.sum():4} {raw:5.1f} {all_[k]:5.1f}  {gain:5.0%}  {better:4.0%}")
print("\n# unit: sessions, less motion in, middle gain, smallest, largest")
for u, v in out.items():
    v = np.array(v)[:, 0]
    print(f"{u}: {len(v):2} sessions, {(v > 0).sum():2} with less motion, middle {np.median(v):4.0%}, {v.min():4.0%} to {v.max():4.0%}")
