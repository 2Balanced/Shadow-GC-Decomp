"""Wave 43, round 14 of fn_80461658: the frame's matrix used without a variable, and the position
copied at other points."""
import os

SCORE = ["fn_80461658"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpWorldObject.c"),
            encoding="utf-8").read()
_a = _src.index("RpWorld *fn_80461658(void *data, rpWorldObjCamera *camera) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
L0 = "    ltm = (RwMatrix *)RwFrameGetLTM(camera->object.object.parent);\n"
P0 = "    pos = ltm->pos;\n"


def v(*pairs):
    fn = FN
    for old, new in pairs:
        assert old in fn, old
        fn = fn.replace(old, new, 1)
    return [(FN, fn)]


REPL = {
    "cur": [],
    "noltm": v(("    RwMatrix *ltm;\n", ""), (L0, ""),
               (P0, "    pos = ((RwMatrix *)RwFrameGetLTM(camera->object.object.parent))->pos;\n")),
    "noltm_first": v(("    RwMatrix *ltm;\n", ""), (L0, "    pos = ((RwMatrix *)RwFrameGetLTM(camera->object.object.parent))->pos;\n"),
                     (P0, "")),
    "pos_first": v((P0, ""), ("    world = (RpWorld *)data;\n", P0 + "    world = (RpWorld *)data;\n")),
}
