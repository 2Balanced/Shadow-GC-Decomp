"""Wave 51 (R2): fn_804754F4 halving statement orders (topological), x0-before-x1 load."""
import itertools
exec(open(__file__.replace("W51l", "W51k")).read().split("orders = {")[0])
base = {
 "c": ["l1x", "l1y", "mx", "my", "r2x", "r2y"],
 "x": ["l1x", "mx", "r2x", "l1y", "my", "r2y"],
 "y": ["l1y", "my", "r2y", "l1x", "mx", "r2x"],
 "p": ["l1x", "l1y", "r2x", "r2y", "mx", "my"],
}
deps = {"l2x": {"l1x", "mx"}, "l2y": {"l1y", "my"}, "r1x": {"r2x", "mx"}, "r1y": {"r2y", "my"}, "l3x": {"l2x", "r1x"}, "l3y": {"l2y", "r1y"}}
orders = {}
for bk, b in base.items():
    for perm in itertools.permutations(list(deps)):
        seen = set(b)
        ok = True
        for s in perm:
            if not deps[s] <= seen:
                ok = False
                break
            seen.add(s)
        if ok:
            orders[bk + "_" + "_".join(perm)] = b + list(perm)
REPL = {k: [(OLD, NEW), (OLDH, "".join(S[x] for x in o))] for k, o in orders.items()}
SCORE = ["fn_804754F4"]
