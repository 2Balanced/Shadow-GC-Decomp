"""Wave 43, round 15 of fn_80461658: the render-order test written inside the walk (hoisted by the
compiler to the end of the loop's preheader, which would put its subfic after the position's
loads, as retail has it)."""
import os

SCORE = ["fn_80461658"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpWorldObject.c"),
            encoding="utf-8").read()
_a = _src.index("RpWorld *fn_80461658(void *data, rpWorldObjCamera *camera) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
B0 = "    backToFront = world->renderOrder == 2;\n"
D0 = "    s32 backToFront;\n"
C0 = "                if ((backToFront && inFront) || (!backToFront && !inFront)) {\n"
assert C0 in FN and B0 in FN and D0 in FN


def v(*pairs):
    fn = FN
    for old, new in pairs:
        assert old in fn, old
        fn = fn.replace(old, new, 1)
    return [(FN, fn)]


REPL = {
    "cur": [],
    "inline": v((B0, ""), (D0, ""), (C0, "                if ((world->renderOrder == 2 && inFront) || (world->renderOrder != 2 && !inFront)) {\n")),
    "inline2": v((B0, ""), (D0, ""), (C0, "                if ((world->renderOrder == 2 && inFront) || (!(world->renderOrder == 2) && !inFront)) {\n")),
    "local": v((B0, ""), (D0, ""), ("                s32 inFront =", "                s32 backToFront = world->renderOrder == 2;\n                s32 inFront =")),
    "local2": v((B0, ""), (D0, ""), ("            RpPlaneSector *plane = (RpPlaneSector *)sector;\n",
                                     "            RpPlaneSector *plane = (RpPlaneSector *)sector;\n            s32 backToFront = world->renderOrder == 2;\n")),
}
