"""Wave 53 (R1): fn_80441188 (30 rows): orders of the tree descent's float declarations (retail
loads the right bound into f1 and t0 into f2, p1 into f1)."""
import itertools
SCORE = ["fn_80441188"]
L = {
 "s": "                    float start = *(float *)((u8 *)&leaves.line.start + R1SplitAxis(split));\n",
 "d": "                    float delta = *(float *)((u8 *)&leaves.line.delta + axis);\n",
 "p1": "                    float p1 = leaves.top->t1 * delta + start;\n",
 "e": "                    float epsilon = *(float *)((u8 *)&leaves.line.epsilon + axis);\n",
 "r": "                    float right = split->right.value - epsilon;\n",
 "p0": "                    float p0 = leaves.top->t0 * delta + start;\n",
 "l": "                    float left = split->left.value + epsilon;\n",
}
_src = open("src/RenderWare/RpCollision.c", "rb").read().decode().replace("\r\n", "\n")
OLD = "".join(L[k] for k in ("p1", "e", "r", "p0", "l"))
assert OLD in _src, "anchor"
REPL = {}
for perm in itertools.permutations(("p1", "e", "r", "p0", "l")):
    if perm.index("e") > perm.index("r") or perm.index("e") > perm.index("l"):
        continue
    if perm == ("p1", "e", "r", "p0", "l"):
        continue
    REPL["_".join(perm)] = [(OLD, "".join(L[k] for k in perm))]
