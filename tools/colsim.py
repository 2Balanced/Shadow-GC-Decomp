#!/usr/bin/env python3
"""Colouring simulator: replays GC/2.7's register colouring on a graph traced by tools/alloctrace.py
and asks which change to the graph would give retail's registers.

    python tools/colsim.py -u Game/Unit -s symbol [--src FILE] [--cls 4|3]
                           [--want 'v42=31,v41=30,...'] [--only] [--greedy N] [--costs]

GC/1.2.5n units (the Dolphin SDK) are traced with tools/alloctrace125.py instead, chosen by the
unit's compiler in build.ninja; the symbol is then the name the compiler sees after the unit's
#defines (fn_80387898 for reverb_std's ReverbSTDCreate). Everything below applies to both.

The function is traced once (alloctrace's compiler run), then everything else is computed here:
- the simulated colours of the traced graph are checked against the compiler's ('selfcheck': the
  virtual registers whose simulated colour differs; it must be empty);
- --want gives retail's register for some nodes (node numbers as alloctrace prints them, with or
  without the 'v'); without --only every other node coloured r13 and up (f14 and up) must keep its
  colour, so a change that fixes the wanted nodes but moves another saved register is not counted;
- the single changes that reach every wanted colour are listed: a node renumbered to any other
  index (the index decides the push order: see the notes below), one to three neighbours added to
  a node (one more coalesced copy, an inline result used as an argument, ...), one or two of its
  coalesced neighbours taken away;
- --greedy N then applies the best change of each kind (renumbering; with --costs also a node's
  spill cost changed by -3..+3) N times in a row and prints the path, for misses that need more
  than one change; --neighbours lets each step add one to three neighbours to a node as well.

What a change means in the source (docs/research-notes.md, 'The register allocator (wave 44)' and
'Levers measured in wave 46/47'): indices are parameters in order, declared locals in reverse
declaration order, value temporaries of statements with cleanup or new expressions, the locals and
results of expanded inline functions, then the back end's temporaries. Renumbering a value above
the declared locals usually means writing it as an inline function's result or a new expression
(Game/AdvSelectMode's StageInfo_/PlaceAt_, Game/CharaColliManager's fn_800C5938); renumbering
among the locals is a declaration-order change. A suggested index below the parameters, or between
two back-end temporaries, has no source form; read the suggestions, do not apply them blindly.

The algorithm reproduced (Coloring.c, see alloctrace's docstring): K free registers; passes over
the nodes in ascending index push every node of degree < K (degrees drop as neighbours are
pushed), until a pass pushes nothing; then the node with the lowest cost/degree goes and the
passes resume. Nodes are coloured in reverse push order with the lowest free register among the
volatile ones and the saved ones already handed out, else the next saved one from r31 (f31) down.
Coalesced nodes take the colour of the node or register they were merged into.
"""
import argparse
import collections
import copy
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import alloctrace  # noqa: E402
import pprobe  # noqa: E402

VOLATILE = {4: [0] + list(range(3, 13)), 3: list(range(0, 14))}


def get_graph(unit, sym, src=None, cls=4):
    """The last colouring round of sym's register class cls, as alloctrace dumps it."""
    cmd = pprobe.unit_cmd(unit)
    k = 2 if "sjiswrap" in cmd[0].lower() else 1
    ver = os.path.normpath(cmd[k - 1]).lower().split(os.sep)[-3:-1]
    if ver == ["gc", "1.2.5n"]:
        return get_graph125(unit, sym, src, cls)
    if ver[0] != "gc" or ver[1] not in alloctrace.ADDRS:
        sys.exit("%s is built with %s; the trace knows GC/2.7's, GC/1.3.2's and GC/1.2.5n's mwcceppc.exe only"
                 % (unit, cmd[k - 1]))
    alloctrace.use_version(ver[1])
    if not src:
        for ext in (".cpp", ".c", ".cp"):
            src = os.path.join(ROOT, "src", unit + ext)
            if os.path.exists(src):
                break
    obj = os.path.join(ROOT, "build", "colsim_" + os.path.basename(unit) + ".o")
    code, out = alloctrace.trace(cmd[k - 1:k] + cmd[k:] + ["-i", "src/" + os.path.dirname(unit), "-w", "off",
                                                            "-c", src, "-o", obj],
                                 ROOT, want=lambda n: n == sym, ir=False)
    if sym not in out:
        sys.exit("no trace of %s (compiler exit %s); names the compiler coloured: %s"
                 % (sym, code, ", ".join(alloctrace.trace.seen[:20])))
    if cls not in out[sym]:
        sys.exit("%s has no register class %d" % (sym, cls))
    g = out[sym][cls][-1]
    g["cls"] = cls
    return g


def get_graph125(unit, sym, src=None, cls=4):
    """The same for a GC/1.2.5n unit, through tools/alloctrace125.py. 1.2.5n numbers the classes
    0 (general) and 1 (float); --cls keeps 2.7's numbers (4, 3) and is translated here. Its nodes
    have the layout of 2.7's (degree = adjacency count, flag 4 = coalesced into 'col'), so the
    replay and the simulation below are shared."""
    import alloctrace125
    c125 = {4: 0, 3: 1}.get(cls, cls)
    code, out, seen = alloctrace125.trace(unit, sym, src)
    if sym not in out:
        sys.exit("no trace of %s (compiler exit %s); names the compiler coloured: %s"
                 % (sym, code, ", ".join(seen[:20])))
    if c125 not in out[sym]:
        sys.exit("%s has no register class %d" % (sym, cls))
    g = out[sym][c125][-1]
    g["cls"] = cls
    return g


def simulate(g, relabel=None):
    """Colours of g's virtual registers ({index: register}); relabel = {index: new index} renumbers
    nodes (fractional indices are fine) before the push order is decided."""
    nodes, nreal = g["nodes"], g["nreal"]
    rl = relabel or {}
    inv = {}
    N = {}
    for i, n in nodes.items():
        j = rl.get(i, i)
        inv[j] = i
        N[j] = {"adj": [rl.get(a, a) for a in n["adj"]], "cost": n["cost"], "flags": n["flags"], "col": n["col"]}
    order = alloctrace.replay({"nodes": N, "K": g["K"], "nreal": nreal})
    col = {}
    used_saved = set()
    next_saved = 31

    def colour_of(j, seen=0):
        if j < nreal:
            return j
        n = N.get(j)
        if n and n["flags"] & 4 and seen < 8:
            t = n["col"]
            t = rl.get(t, t) if t >= nreal else t
            return colour_of(t, seen + 1) if t != j else None
        return col.get(j)

    vol = VOLATILE.get(g.get("cls", 4), VOLATILE[4])
    for i, _how, _d, _c in reversed(order):
        forbidden = set()
        for j in N[i]["adj"]:
            c = colour_of(j)
            if c is not None:
                forbidden.add(c)
        pick = None
        for r in sorted(vol + sorted(used_saved)):
            if r not in forbidden:
                pick = r
                break
        if pick is None:
            r = next_saved
            while r in forbidden:
                r -= 1
            pick = r
            used_saved.add(r)
            next_saved = r - 1
        col[i] = pick
    return {inv[i]: c for i, c in col.items() if i >= nreal}


def add_neighbours(g, t, k):
    g = copy.deepcopy(g)
    nid = max(g["nodes"]) + 1
    for _ in range(k):
        g["nodes"][nid] = {"adj": [t], "cost": 0, "flags": 4, "col": 0, "x8": 0, "p": 0}
        g["nodes"][t]["adj"].append(nid)
        nid += 1
    return g


def drop_coalesced(g, t):
    g = copy.deepcopy(g)
    for j in g["nodes"][t]["adj"]:
        if j >= g["nreal"] and g["nodes"][j]["flags"] & 4:
            g["nodes"][t]["adj"].remove(j)
            g["nodes"][j]["adj"].remove(t)
            return g
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("-u", "--unit", required=True)
    ap.add_argument("-s", "--symbol", required=True)
    ap.add_argument("--src", default="")
    ap.add_argument("--cls", type=int, default=4, help="register class: 4 general, 3 float")
    ap.add_argument("--want", default="", help="retail's registers: 'v42=31,v41=30' (r or f numbers)")
    ap.add_argument("--only", action="store_true", help="score the wanted nodes only")
    ap.add_argument("--greedy", type=int, default=0, help="chain up to N best changes")
    ap.add_argument("--costs", action="store_true", help="let --greedy change spill costs too")
    ap.add_argument("--neighbours", action="store_true", help="let --greedy add 1-3 neighbours to a node too")
    a = ap.parse_args()

    g = get_graph(a.unit, a.symbol, a.src or None, a.cls)
    pre = "r" if a.cls == 4 else "f"
    base = simulate(g)
    bad = [i for i in base if not g["nodes"][i]["flags"] & 4 and base[i] != g["nodes"][i]["col"]]
    print("class %d K=%d nodes=%d selfcheck %s" % (a.cls, g["K"], len(g["nodes"]), bad or "ok"))
    floor = 13 if a.cls == 4 else 14
    want = {} if a.only else {i: c for i, c in base.items() if c >= floor and not g["nodes"][i]["flags"] & 4}
    for kv in filter(None, a.want.replace(" ", "").split(",")):
        k, v = kv.split("=")
        want[int(k.lstrip("v"))] = int(v.lstrip("rf"))
    if not a.want:
        for i in sorted(want, key=lambda i: -want[i]):
            print("  v%-4d %s%d" % (i, pre, want[i]))
        return

    def score(gg, rl=None):
        c = simulate(gg, rl)
        return sum(1 for k, v in want.items() if c.get(k) != v)

    print("wrong now: %d of %d" % (score(g), len(want)))
    V = [i for i in g["nodes"] if i >= g["nreal"] and not g["nodes"][i]["flags"] & 4]
    top = max(g["nodes"])
    found = collections.defaultdict(list)
    best = []
    for x in V:
        for p in range(31, top + 1):
            s = score(g, {x: p + 0.5})
            best.append((s, "v%d renumbered to %.1f" % (x, p + 0.5)))
            if s == 0:
                found[x].append(p + 0.5)
    for x in sorted(found):
        runs = []
        for p in found[x]:
            if runs and p == runs[-1][1] + 1:
                runs[-1][1] = p
            else:
                runs.append([p, p])
        print("  v%d renumbered to %s" % (x, ", ".join("%.1f" % a if a == b else "%.1f..%.1f" % (a, b)
                                                      for a, b in runs)))
    for x in V:
        for k in (1, 2, 3):
            s = score(add_neighbours(g, x, k))
            best.append((s, "v%d +%d neighbours" % (x, k)))
            if s == 0:
                print("  v%d with %d more neighbour(s)" % (x, k))
                break
        gg = g
        for k in (1, 2):
            gg = drop_coalesced(gg, x) if gg else None
            if gg is None:
                break
            s = score(gg)
            best.append((s, "v%d -%d coalesced neighbours" % (x, k)))
            if s == 0:
                print("  v%d with %d coalesced neighbour(s) fewer" % (x, k))
    if not found:
        best.sort(key=lambda t: t[0])
        print("no single change; closest:", "; ".join("%s (%d wrong)" % (d, s) for s, d in best[:5]))

    if a.greedy:
        gg, rl, cur, path = g, {}, score(g), []
        for step in range(a.greedy):
            pick = None
            for x in V:
                for p in range(31, top + 1):
                    r2 = dict(rl)
                    r2[x] = p + 0.3 + 0.01 * step
                    s = score(gg, r2)
                    if pick is None or s < pick[0]:
                        pick = (s, "v%d -> %.2f" % (x, r2[x]), gg, r2)
                if a.neighbours:
                    for k in (1, 2, 3):
                        g2 = add_neighbours(gg, x, k)
                        s = score(g2, rl)
                        if s < pick[0]:
                            pick = (s, "v%d +%d neighbours" % (x, k), g2, rl)
                if a.costs:
                    for d in (-3, -2, -1, 1, 2, 3):
                        g2 = copy.deepcopy(gg)
                        g2["nodes"][x]["cost"] = max(0, g2["nodes"][x]["cost"] + d)
                        s = score(g2, rl)
                        if s < pick[0]:
                            pick = (s, "v%d cost %+d" % (x, d), g2, rl)
            if pick[0] >= cur:
                break
            cur, gg, rl = pick[0], pick[2], pick[3]
            path.append(pick[1])
            print("  greedy %d: %d wrong after %s" % (step + 1, cur, ", ".join(path)))
            if cur == 0:
                break
        if path and cur:
            c = simulate(gg, rl)
            print("  still wrong: " + ", ".join("v%d %s%s (want %s%d)" % (k, pre, c.get(k), pre, v)
                                                for k, v in sorted(want.items()) if c.get(k) != v))


if __name__ == "__main__":
    main()
