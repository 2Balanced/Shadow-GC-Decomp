"""Wave 43, round 12 of fn_80461658: const pointees (the scheduler's freedom with the loads)."""
import os

SCORE = ["fn_80461658"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpWorldObject.c"),
            encoding="utf-8").read()
_a = _src.index("RpWorld *fn_80461658(void *data, rpWorldObjCamera *camera) {")
_e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
PROTO = "RpWorld *fn_80461658(void *data, rpWorldObjCamera *camera);\n"


def v(*pairs, proto=None):
    fn = FN
    for old, new in pairs:
        assert old in fn, old
        fn = fn.replace(old, new, 1)
    out = [(FN, fn)]
    if proto:
        out.append((PROTO, proto))
    return out


CL = ("    RwMatrix *ltm;\n", "    const RwMatrix *ltm;\n")
CW = ("    RpWorld *world;\n", "    const RpWorld *world;\n")
CC = ("RpWorld *fn_80461658(void *data, rpWorldObjCamera *camera) {\n",
      "RpWorld *fn_80461658(void *data, const rpWorldObjCamera *camera) {\n")
CCP = "RpWorld *fn_80461658(void *data, const rpWorldObjCamera *camera);\n"
CD = ("RpWorld *fn_80461658(void *data, rpWorldObjCamera *camera) {\n",
      "RpWorld *fn_80461658(const void *data, rpWorldObjCamera *camera) {\n")
CDP = "RpWorld *fn_80461658(const void *data, rpWorldObjCamera *camera);\n"
REPL = {
    "cur": [],
    "cltm": v(CL),
    "cworld": v(CW, ("    return world;\n", "    return (RpWorld *)world;\n")),
    "cltm_cworld": v(CL, CW, ("    return world;\n", "    return (RpWorld *)world;\n")),
}
