"""Wave 43, round 8 of fn_80461658: the world between ltm and the list offset (retail r24/r23)."""
import os

SCORE = ["fn_80461658"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpWorldObject.c"),
            encoding="utf-8").read()
_a = _src.index("RpWorld *fn_80461658(RpWorld *world, rpWorldObjCamera *camera) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
H0 = "RpWorld *fn_80461658(RpWorld *world, rpWorldObjCamera *camera) {\n"
PROTO = "RpWorld *fn_80461658(RpWorld *world, rpWorldObjCamera *camera);\n"


def v(head, *pairs, proto=None):
    fn = FN.replace(H0, head, 1)
    for old, new in pairs:
        assert old in fn, old
        fn = fn.replace(old, new, 1)
    out = [(FN, fn)]
    if proto:
        out.append((PROTO, proto))
    return out


VH = "RpWorld *fn_80461658(void *data, rpWorldObjCamera *camera) {\n"
VP = "RpWorld *fn_80461658(void *data, rpWorldObjCamera *camera);\n"
REPL = {"cur": []}
for name, anchor in [("aLtm", "    RwMatrix *ltm;\n"), ("aCount", "    s32 count;\n"), ("aOff", "    s32 offset;\n"),
                     ("top", "    RpSector *stack[64];\n")]:
    REPL["void_" + name] = v(VH, (anchor, (anchor + "    RpWorld *world = (RpWorld *)data;\n") if name != "top"
                                  else ("    RpWorld *world = (RpWorld *)data;\n" + anchor)), proto=VP)
    REPL["copy_" + name] = v("RpWorld *fn_80461658(RpWorld *arg, rpWorldObjCamera *camera) {\n",
                             (anchor, (anchor + "    RpWorld *world = arg;\n") if name != "top"
                              else ("    RpWorld *world = arg;\n" + anchor)),
                             proto="RpWorld *fn_80461658(RpWorld *arg, rpWorldObjCamera *camera);\n")
    REPL["cc_" + name] = v("RpWorld *fn_80461658(RpWorld *arg, rpWorldObjCamera *camera) {\n",
                           (anchor, (anchor + "    RpWorld *const world = arg;\n") if name != "top"
                            else ("    RpWorld *const world = arg;\n" + anchor)),
                           proto="RpWorld *fn_80461658(RpWorld *arg, rpWorldObjCamera *camera);\n")
