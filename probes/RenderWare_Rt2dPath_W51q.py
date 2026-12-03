"""Wave 51 (R2): fn_804754F4 halving: all orders of the six first-level statements."""
import itertools
exec(open(__file__.replace("W51q", "W51k")).read().split("orders = {")[0])
orders = {}
for perm in itertools.permutations(["l1x", "l1y", "mx", "my", "r2x", "r2y"]):
    orders["q_" + "_".join(perm)] = list(perm) + ["l2y", "l2x", "r1x", "r1y", "l3x", "l3y"]
REPL = {k: [(OLD, NEW), (OLDH, "".join(S[x] for x in o))] for k, o in orders.items()}
SCORE = ["fn_804754F4"]
