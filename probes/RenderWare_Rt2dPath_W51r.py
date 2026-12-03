"""Wave 51 (R2): fn_804754F4 halving: best first-level orders x all second-level orders."""
import itertools
exec(open(__file__.replace("W51r", "W51k")).read().split("orders = {")[0])
bases = ["l1x_mx_l1y_my_r2x_r2y", "l1x_mx_my_l1y_r2x_r2y", "mx_l1x_l1y_my_r2x_r2y", "mx_l1x_my_l1y_r2x_r2y", "mx_my_l1x_l1y_r2x_r2y",
         "l1x_mx_my_r2x_l1y_r2y", "mx_l1x_my_r2x_l1y_r2y", "mx_my_l1x_r2x_l1y_r2y"]
deps = {"l2x": {"l1x", "mx"}, "l2y": {"l1y", "my"}, "r1x": {"r2x", "mx"}, "r1y": {"r2y", "my"}, "l3x": {"l2x", "r1x"}, "l3y": {"l2y", "r1y"}}
orders = {}
for bi, b in enumerate(bases):
    b = b.split("_")
    for perm in itertools.permutations(list(deps)):
        seen = set(b); ok = True
        for s in perm:
            if not deps[s] <= seen:
                ok = False; break
            seen.add(s)
        if ok:
            orders["r%d_" % bi + "_".join(perm)] = b + list(perm)
REPL = {k: [(OLD, NEW), (OLDH, "".join(S[x] for x in o))] for k, o in orders.items()}
SCORE = ["fn_804754F4"]
