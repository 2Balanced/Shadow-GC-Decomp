"""Wave 53 (R1): fn_80441188 (17 rows): the tree descent's recip declared with the block's other
floats (as the sector descent's), at each place, with the float declaration orders."""
import itertools
SCORE = ["fn_80441188"]
L = {
 "s": "                    float start = *(float *)((u8 *)&leaves.line.start + axis);\n",
 "d": "                    float delta = *(float *)((u8 *)&leaves.line.delta + axis);\n",
 "p1": "                    float p1 = leaves.top->t1 * delta + start;\n",
 "e": "                    float epsilon = *(float *)((u8 *)&leaves.line.epsilon + axis);\n",
 "r": "                    float right = split->right.value - epsilon;\n",
 "p0": "                    float p0 = leaves.top->t0 * delta + start;\n",
 "l": "                    float left = split->left.value + epsilon;\n",
}
AX = "                    u32 axis = R1SplitAxis(split);\n"
REC = "                            float recip;\n"
KEYS = ("s", "d", "p1", "e", "r", "p0", "l")
OLD = AX + "".join(L[k] for k in KEYS)
REPL = {}
for perm in [("p1", "e", "r", "p0", "l"), ("p1", "e", "p0", "r", "l"), ("p1", "p0", "e", "r", "l"), ("e", "p1", "p0", "r", "l")]:
    body = [L["s"], L["d"]] + [L[k] for k in perm]
    for pos in range(len(body) + 1):
        nb = body[:pos] + ["                    float recip;\n"] + body[pos:]
        REPL["%s_r%d" % ("_".join(perm), pos)] = [(REC, ""), (OLD, AX + "".join(nb))]
    REPL["%s_ax" % "_".join(perm)] = [(REC, ""), (OLD, "                    float recip;\n" + AX + "".join(body))]
