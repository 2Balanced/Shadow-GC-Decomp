"""Wave 43, round 9 of fn_80461658: where the world is taken from the callback's data (retail copies
r3 to r24 before reading the camera's frame through r4)."""
import os

SCORE = ["fn_80461658"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpWorldObject.c"),
            encoding="utf-8").read()
_a = _src.index("RpWorld *fn_80461658(void *data, rpWorldObjCamera *camera) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
W0 = "    RpWorld *world = (RpWorld *)data;\n"


def v(*pairs):
    fn = FN
    for old, new in pairs:
        assert old in fn, old
        fn = fn.replace(old, new, 1)
    return [(FN, fn)]


REPL = {"cur": []}
for name, anchor in [("first", "    ext = CAMERAWORLDEXT(camera);\n"), ("aExt", "    depth = 0;\n"),
                     ("aCount", "    offset = 0;\n"), ("aLtm", "    backToFront = world->renderOrder == 2;\n")]:
    if name == "aLtm":
        REPL["as_" + name] = v((W0, "    RpWorld *world;\n"),
                               (anchor, "    world = (RpWorld *)data;\n" + anchor))
    elif name == "first":
        REPL["as_" + name] = v((W0, "    RpWorld *world;\n"), (anchor, "    world = (RpWorld *)data;\n" + anchor))
    else:
        REPL["as_" + name] = v((W0, "    RpWorld *world;\n"), (anchor, anchor + "    world = (RpWorld *)data;\n"))
REPL["ltm_init"] = v(("    RwMatrix *ltm;\n", ""), (W0, W0 + "    RwMatrix *ltm;\n"))
REPL["cam_first"] = v(("    ext = CAMERAWORLDEXT(camera);\n    depth = 0;\n    count = 0;\n    offset = 0;\n"
                       "    ltm = (RwMatrix *)RwFrameGetLTM(camera->object.object.parent);\n",
                       "    ltm = (RwMatrix *)RwFrameGetLTM(camera->object.object.parent);\n"
                       "    ext = CAMERAWORLDEXT(camera);\n    depth = 0;\n    count = 0;\n    offset = 0;\n"))
