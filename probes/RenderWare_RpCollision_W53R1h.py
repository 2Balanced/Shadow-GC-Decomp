"""Wave 53 (R1): fn_80441188 (28 rows): orders of the sector descent's float declarations."""
import itertools
SCORE = ["fn_80441188"]
L = {
 "p1": "            float p1 = sectors.top->t1 * delta + start;\n",
 "e": "            float epsilon = *(float *)((u8 *)&sectors.line.epsilon + plane->type);\n",
 "r": "            float right = plane->rightValue - epsilon;\n",
 "p0": "            float p0 = sectors.top->t0 * delta + start;\n",
 "l": "            float left = plane->leftValue + epsilon;\n",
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
REC = "            float recip;\n"
REPL["recip_last"] = [(REC, ""), (L["l"], L["l"] + REC)]
REPL["recip_first"] = [(REC, ""), ("            float start = *(float *)((u8 *)&sectors.line.start + plane->type);\n", REC + "            float start = *(float *)((u8 *)&sectors.line.start + plane->type);\n")]
