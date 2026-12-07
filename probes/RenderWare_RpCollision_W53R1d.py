"""Wave 53 (R1): fn_80441188 on fields (32 rows): the descents' recip (tree: loaded after the
push as in the sector descent; sector: its declaration place for f2/f6)."""
import itertools
SCORE = ["fn_80441188"]
TR = "                            float recip = *(float *)((u8 *)&leaves.line.recip + axis);\n                            leaves.top++;\n"
TRN = "                            float recip;\n                            leaves.top++;\n                            recip = *(float *)((u8 *)&leaves.line.recip + axis);\n"
SR = "                    float recip;\n                    sectors.top++;\n                    recip = *(float *)((u8 *)&sectors.line.recip + plane->type);\n"
SRO = "                    sectors.top++;\n                    recip = *(float *)((u8 *)&sectors.line.recip + plane->type);\n"
PL = "            R1PlaneSector *plane = (R1PlaneSector *)sectors.top->sector;\n"
LEFT = "            float left = plane->leftValue + epsilon;\n"
EPS = "            float epsilon = *(float *)((u8 *)&sectors.line.epsilon + plane->type);\n"
TOPS = {
 "s0": [],
 "s_pl": [(SR, SRO), (PL, PL + "            float recip;\n")],
 "s_left": [(SR, SRO), (LEFT, LEFT.replace("float left = plane->leftValue + epsilon;", "float left = plane->leftValue + epsilon;\n            float recip;"))],
 "s_eps": [(SR, SRO), (EPS, EPS + "            float recip;\n")],
}
TT = {"t0": [], "t1": [(TR, TRN)]}
REPL = {}
for (a, ra), (b, rb) in itertools.product(TOPS.items(), TT.items()):
    REPL[a + "_" + b] = ra + rb
