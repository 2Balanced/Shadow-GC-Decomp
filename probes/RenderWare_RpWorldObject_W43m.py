"""Wave 43, round 13 of fn_80461658: the render order read early and compared late (retail: the
order's load first, its subfic after two of the position's loads)."""
import os

SCORE = ["fn_80461658"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpWorldObject.c"),
            encoding="utf-8").read()
_a = _src.index("RpWorld *fn_80461658(void *data, rpWorldObjCamera *camera) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
B0 = "    backToFront = world->renderOrder == 2;\n"
SEQ = ("    world = (RpWorld *)data;\n    backToFront = world->renderOrder == 2;\n    planes = camera->frustumPlanes;\n"
       "    pos = ltm->pos;\n")
assert SEQ in FN


def v(*pairs):
    fn = FN
    for old, new in pairs:
        assert old in fn, old
        fn = fn.replace(old, new, 1)
    return [(FN, fn)]


REPL = {"cur": []}
D = ("    RwMatrix *ltm;\n", "    RwMatrix *ltm;\n    s32 order;\n")
REPL["ord_pos"] = v(D, (SEQ, "    world = (RpWorld *)data;\n    order = world->renderOrder;\n    planes = camera->frustumPlanes;\n"
                       "    pos = ltm->pos;\n    backToFront = order == 2;\n"))
REPL["ord_pos2"] = v(D, (SEQ, "    world = (RpWorld *)data;\n    order = world->renderOrder;\n    pos = ltm->pos;\n"
                        "    backToFront = order == 2;\n    planes = camera->frustumPlanes;\n"))
REPL["ord_inf"] = v(D, (SEQ, "    world = (RpWorld *)data;\n    order = world->renderOrder;\n    planes = camera->frustumPlanes;\n"
                       "    pos = ltm->pos;\n"), ("    inf = camera->frustumBoundBox.inf;\n",
                                                  "    backToFront = order == 2;\n    inf = camera->frustumBoundBox.inf;\n"))
D2 = ("    RpSector *stack[64];\n", "    s32 order;\n    RpSector *stack[64];\n")
REPL["ord_top_pos"] = v(D2, (SEQ, "    world = (RpWorld *)data;\n    order = world->renderOrder;\n    planes = camera->frustumPlanes;\n"
                            "    pos = ltm->pos;\n    backToFront = order == 2;\n"))
