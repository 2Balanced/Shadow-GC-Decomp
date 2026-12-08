"""Wave 59 (R3): fn_804754F4's halving statements in every order (first level x the current
second level, and the current first level x every second-level order), scored by the float
registers of each computed value against retail's (build/t/np.py regC/regH), not by rows: retail's
block order is a post-allocation schedule."""
import itertools
SCORE = ["fn_804754F4"]
ST = {
    "l1x": "            left[1].x = 0.5f * (x0 + x1);\n",
    "mx": "            mid.x = 0.5f * (x1 + p[2].x);\n",
    "l1y": "            left[1].y = 0.5f * (y0 + y1);\n",
    "my": "            mid.y = 0.5f * (y1 + p[2].y);\n",
    "r2x": "            right[2].x = 0.5f * (p[3].x + p[2].x);\n",
    "r2y": "            right[2].y = 0.5f * (p[3].y + p[2].y);\n",
    "l2y": "            left[2].y = 0.5f * (left[1].y + mid.y);\n",
    "l2x": "            left[2].x = 0.5f * (left[1].x + mid.x);\n",
    "r1x": "            right[1].x = 0.5f * (right[2].x + mid.x);\n",
    "r1y": "            right[1].y = 0.5f * (right[2].y + mid.y);\n",
    "l3x": "            left[3].x = 0.5f * (left[2].x + right[1].x);\n",
    "l3y": "            left[3].y = 0.5f * (left[2].y + right[1].y);\n",
}
CUR1 = ["l1x", "mx", "l1y", "my", "r2x", "r2y"]
CUR2 = ["l2y", "l2x", "r1x", "r1y", "l3x", "l3y"]
OLD = "".join(ST[s] for s in CUR1 + CUR2)
DEP = {"l3x": ("l2x", "r1x"), "l3y": ("l2y", "r1y")}
REPL = {}
import os
MODE = os.environ.get("W59C", "1")
if MODE == "1":
    for o in itertools.permutations(CUR1):
        REPL["a_" + "_".join(o)] = [(OLD, "".join(ST[s] for s in list(o) + CUR2))]
else:
    for o in itertools.permutations(CUR2):
        if any(o.index(d) > o.index(k) for k, ds in DEP.items() for d in ds):
            continue
        REPL["b_" + "_".join(o)] = [(OLD, "".join(ST[s] for s in CUR1 + list(o)))]
