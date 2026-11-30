# Wave 44: the perspective frustum (fn_804842C8): the right, up and offset vectors as scalars in
# sampled declaration orders (retail keeps seven float values in saved registers, GC/2.7 eight
# with RwV3d locals). Run with build/t/rs.py, then build/t/climb.py.
import os, random, re
SCORE = ["fn_804842C8"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwCamera.c"), encoding="utf-8").read()
_a = _src.index("void fn_804842C8(RwCamera *camera) {")
_e = _src.index("\n}\n", _a)
FN = _src[_a:_e]
D_OLD = "    RwV3d right;\n    RwV3d up;\n    RwV3d offset;\n"
assert D_OLD in FN
_b = FN.index(D_OLD)
_c = FN.index("    right.x = ltm->right.x")
OLD = FN[_b:_c]          # declarations from `right` to the first statement
REST_OLD = FN[_c:]
NAMES = ["rightX", "rightY", "rightZ", "upX", "upY", "upZ", "offsetX", "offsetY", "offsetZ"]
def scal(t):
    for v in ("right", "up", "offset"):
        t = re.sub(r"(?<![>.\w])%s\.([xyz])" % v, lambda m: v + m.group(1).upper(), t)
    return t
REST_NEW = scal(REST_OLD)
TAILD = OLD[len(D_OLD):]   # edge, i, corner declarations
def text(order):
    return "".join("    f32 %s;\n" % n for n in order) + "\n"
def GEN():
    rng = random.Random(4406)
    seen = set()
    while len(seen) < 4000:
        o = list(NAMES); rng.shuffle(o)
        if tuple(o) in seen: continue
        seen.add(tuple(o))
        yield text(o), [(D_OLD, "@@DECL@@"), (REST_OLD, REST_NEW), ("@@DECL@@", text(o).rstrip("\n") + "\n")]
