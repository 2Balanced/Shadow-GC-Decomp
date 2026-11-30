"""Wave 43, round 11 of fn_80461658: the render-order test's spelling (retail schedules its subfic
two loads later)."""
import os

SCORE = ["fn_80461658"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpWorldObject.c"),
            encoding="utf-8").read()
_a = _src.index("RpWorld *fn_80461658(void *data, rpWorldObjCamera *camera) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
B0 = "    backToFront = world->renderOrder == 2;\n"
P0 = "    pos = ltm->pos;\n"


def v(*pairs):
    fn = FN
    for old, new in pairs:
        assert old in fn, old
        fn = fn.replace(old, new, 1)
    return [(FN, fn)]


REPL = {
    "cur": [],
    "tern": v((B0, "    backToFront = world->renderOrder == 2 ? 1 : 0;\n")),
    "if": v((B0, "    backToFront = 0;\n    if (world->renderOrder == 2) {\n        backToFront = 1;\n    }\n")),
    "ifelse": v((B0, "    if (world->renderOrder == 2) {\n        backToFront = 1;\n    } else {\n        backToFront = 0;\n    }\n")),
    "not": v((B0, "    backToFront = !(world->renderOrder - 2);\n")),
    "posptr": v((P0, "    pos = *(const RwV3d *)&ltm->pos;\n")),
    "posfld": v((P0, "    pos.x = ltm->pos.x;\n    pos.y = ltm->pos.y;\n    pos.z = ltm->pos.z;\n")),
    "local_order": v((B0, "    {\n        s32 order = world->renderOrder;\n\n        backToFront = order == 2;\n    }\n")),
}
