#!/usr/bin/env python3
"""Values, turn ranks, chances and the verdict by rule.md, from what run_replay.py printed.

    python3 verdict.py evidence-four.txt
"""
import json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FOUR = ("T1", "P1", "C13", "T6")
WANDER = ("200", "600", "3000")
MOST_TURNS, MOST_CHANCE = 1, .01
DRAWS = 1000000
SETS = 1000


# --- one telescope ---

def telescope(sessions):
    """sessions: (evening, gain, the 23 gains of the turned starting points) of one telescope in one order."""
    nights = {}
    for day, gain, wrong in sessions:
        nights.setdefault(day, []).append([gain] + list(wrong))
    days = sorted(nights)
    G = np.array([np.mean(nights[d], axis=0) for d in days])       # night x (right place, 23 turns)
    v = np.median(G, axis=0)                                       # the same turn for all nights
    out = dict(days=days, gains=G[:, 0].tolist(), sessions=[len(nights[d]) for d in days], values=v.tolist(), value=float(v[0]),
               helped=int((G[:, 0] > 0).sum()), nights=len(days), as_good=int((v[1:] >= v[0]).sum()))
    out["night_as_good"] = [int((g[1:] >= g[0]).sum()) for g in G]
    out["passes"] = bool(out["value"] > 0 and 2 * out["helped"] > out["nights"] and out["as_good"] <= MOST_TURNS)
    return out


# --- chances from the made-up sets without a wave ---

def shares(null, units, value):
    """For each wander time: the share of made-up sets whose mean value over `units` is at least `value`."""
    out = {}
    for tau in WANDER:
        v = [np.array(null[tau][u]) for u in units]
        if len(v) == 1:
            m = v[0]
        elif len(v) == 2:
            m = ((v[0][:, None] + v[1][None]) / 2).ravel()         # every set of one with every set of the other
        else:
            rng = np.random.default_rng(1)
            m = np.mean([a[rng.integers(0, len(a), DRAWS)] for a in v], axis=0)
        least = min(len(a) for a in v)
        out[tau] = max(float((m >= value).mean()), 1 / (least + 1))   # never told smaller than one set in all
    return out


# --- the verdict ---

def decide(passes, chance_t1_t6):
    if passes["T1"] and passes["T6"]:
        return "works on the S30 family" if chance_t1_t6 <= MOST_CHANCE else "undecided"
    if passes["T6"] and passes["C13"] and not passes["P1"]:
        return "works only on strong waves"
    if not passes["T1"] and not passes["T6"]:
        return "does not work on the S30 family"
    return "undecided"


def judge(T, null):
    """T: telescope() of each of the four. Returns chances and verdict."""
    c = {u: shares(null, [u], T[u]["value"]) for u in FOUR}
    c["T1 with T6"] = shares(null, ["T1", "T6"], (T["T1"]["value"] + T["T6"]["value"]) / 2)
    return c, decide({u: T[u]["passes"] for u in FOUR}, max(c["T1 with T6"].values()))


def together(T, units):
    """Of all ways to turn each telescope by its own of 24 steps, how many give a mean at least as good; the right one counts."""
    v = [np.array(T[u]["values"]) for u in units]
    m = v[0]
    for a in v[1:]:
        m = np.add.outer(m, a)
    right = m[(0,) * len(v)]
    return int((m >= right - 1e-12).sum()), m.size


# --- telling it ---

def pc(x):
    return f"{100 * x:.1f} %"


def high(null, u):
    return max(float(np.percentile(null[tau][u], 99)) for tau in WANDER)


def main(path):
    R = [json.loads(line[5:]) for line in open(path) if line.startswith("json ")]
    if {r["unit"] for r in R} != set(FOUR):
        sys.exit("this output does not hold the four telescopes")
    if not any(line.startswith("the instrumented copy and the unchanged replay agree") for line in open(path)):
        sys.exit("this output does not end as a whole run ends")
    import run_replay
    if "rule.md sha256 " + run_replay.sealed() not in [line.strip() for line in open(path)]:
        sys.exit("this output was not made under the sealed rule")
    null = json.load(open(os.path.join(HERE, "null-values.json")))["values"]
    if any(len(null[tau][u]) != SETS or not np.isfinite(null[tau][u]).all() for tau in WANDER for u in FOUR):
        sys.exit(f"null-values.json does not hold {SETS} values for each telescope and wander time")
    for line in open(path):
        if line.startswith(("rule.md sha256", "rule.sha256 sha256", "sealed at", "run number", "started")):
            print(line.strip())
    told = {}
    for order in ("main", "plain"):
        print(f"\n## {order} order" + (": learns from earlier evenings only; the verdict rests on it" if order == "main" else
              ": learns from every session before, the same evening included; told only"))
        T = {}
        for u in FOUR:
            S = [r for r in R if r["unit"] == u and r["order"] == order]
            T[u] = t = telescope([(r["evening"], r["gain"], r["wrong"]) for r in S if r["left_out"] is None])
            print(f"\n# {u}: evening, session | gain | wrong starting points (of 23) that do as well")
            for r in S:
                print(f"  {r['evening']} {r['name'][:44]:44} | " + (f"left out, {r['left_out']}" if r["left_out"] else f"{pc(r['gain']):>7} | {r['as_good']:2}"))
            print("  nights: " + "; ".join(f"{d} {pc(g)} ({n} session{'s' * (n > 1)}, {k} of 23)" for d, g, n, k in
                                           zip(t["days"], t["gains"], t["sessions"], t["night_as_good"])))
        c, says = judge(T, null)
        c["the four"] = shares(null, FOUR, float(np.mean([T[u]["value"] for u in FOUR])))
        told[order] = (T, c, says)
        print("\n# telescope: value (median of its nights) | nights helped | turns of 23 as good | chance without a wave at wander 200, 600, 3000 s, the largest counts | only 1 % of the sets without a wave lie above | passes")
        for u in FOUR:
            t = T[u]
            print(f"  {u:4} {pc(t['value']):>7} | {t['helped']} of {t['nights']} | {t['as_good']:2} | " +
                  ", ".join(pc(x) for x in c[u].values()) + f" -> {pc(max(c[u].values()))} | {100 * high(null, u):.2f} % | {'PASSES' if t['passes'] else 'does not pass'}")
        for name, units in (("T1 with T6", ("T1", "T6")), ("the four", FOUR)):
            n, of = together(T, units)
            print(f"  {name}: mean of the values {pc(np.mean([T[u]['value'] for u in units]))} | chance " +
                  ", ".join(pc(x) for x in c[name].values()) + f" -> {pc(max(c[name].values()))} | {n} of {of} ways to turn them do as well, the right one counted")
    T, c, says = told["main"]
    good = [u for u in FOUR if T[u]["passes"]]
    print(f"\nVERDICT: {says}. Passed: {', '.join(good) or 'none'}. Not passed: {', '.join(u for u in FOUR if u not in good) or 'none'}.")
    but = [u for u in FOUR if not T[u]["passes"] and T[u]["value"] > 0 and 2 * T[u]["helped"] > T[u]["nights"]]
    if but:
        print(f"Not passed though the value is above 0 and more than half of the nights are helped (too many wrong turns do as well): {', '.join(but)}.")
    print(f"(in the plain order, told only: {told['plain'][2]}; passed: {', '.join(u for u in FOUR if told['plain'][0][u]['passes']) or 'none'})")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
