# Wave 44: the perspective frustum (fn_804842C8): W44b's scalars plus locals for the values retail
# keeps in registers (the frame's right vector, the view window, the negated offset), sampled
# declaration orders. Run with build/t/rs.py, then build/t/climb.py.
import os, random, re, importlib.util
_p = os.path.join(os.path.dirname(__file__), "RenderWare_RwCamera_W44b.py")
_s = importlib.util.spec_from_file_location("w44b", _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SCORE = ["fn_804842C8"]
_fn = _m._src[_m._a:_m._e]
H_A = _fn.index("    right.x = ltm->right.x"); H_B = _fn.index("    corners[0] = temp;")
HEAD_OLD = _fn[H_A:H_B]
T_A = H_B; T_B = _fn.index("    for (i = 0; i < 4; i++) {")
MID_OLD = _fn[T_A:T_B]
LOOP_OLD = _fn[T_B:_fn.index("    camera->frustumPlanes[0].plane.normal = ltm->at;")]
D_OLD = _m.D_OLD
def variant(rng):
    opts = {k: rng.choice([0, 1]) for k in ("lr", "win", "neg", "lu", "two")}
    names = list(_m.NAMES)
    st = []
    RX, RY, RZ = "ltm->right.x", "ltm->right.y", "ltm->right.z"
    UX, UY, UZ = "ltm->up.x", "ltm->up.y", "ltm->up.z"
    WX, WY = "camera->viewWindow.x", "camera->viewWindow.y"
    NEG = "-camera->viewOffset.x"
    if opts["lr"]:
        names += ["ltmRightX", "ltmRightY", "ltmRightZ"]; st += ["ltmRightX = ltm->right.x;", "ltmRightY = ltm->right.y;", "ltmRightZ = ltm->right.z;"]; RX, RY, RZ = "ltmRightX", "ltmRightY", "ltmRightZ"
    if opts["lu"]:
        names += ["ltmUpX", "ltmUpY", "ltmUpZ"]; UX, UY, UZ = "ltmUpX", "ltmUpY", "ltmUpZ"
    if opts["win"]:
        names += ["windowX"]; st += ["windowX = camera->viewWindow.x;"]; WX = "windowX"
    if opts["neg"]:
        names += ["negOffsetX"]
    body = st + ["rightX = %s * %s;" % (RX, WX), "rightY = %s * %s;" % (RY, WX), "rightZ = %s * %s;" % (RZ, WX),
        "temp.x = ltm->at.x + rightX;", "temp.y = ltm->at.y + rightY;", "temp.z = ltm->at.z + rightZ;"]
    if opts["lu"]: body += ["ltmUpX = ltm->up.x;", "ltmUpY = ltm->up.y;", "ltmUpZ = ltm->up.z;"]
    body += ["upX = %s * %s;" % (UX, WY), "upY = %s * %s;" % (UY, WY), "upZ = %s * %s;" % (UZ, WY),
        "temp.x = temp.x + upX;", "temp.y = temp.y + upY;", "temp.z = temp.z + upZ;"]
    if opts["neg"]: body += ["negOffsetX = -camera->viewOffset.x;"]; NEG = "negOffsetX"
    body += ["offsetX = %s * %s;" % (RX, NEG), "offsetY = %s * %s;" % (RY, NEG), "offsetZ = %s * %s;" % (RZ, NEG),
        "offsetX += %s * camera->viewOffset.y;" % UX, "offsetY += %s * camera->viewOffset.y;" % UY, "offsetZ += %s * camera->viewOffset.y;" % UZ]
    rng.shuffle(names)
    decl = "".join("    f32 %s;\n" % n for n in names)
    return decl, "".join("    " + b + "\n" for b in body)
REST = _m.scal(MID_OLD), _m.scal(LOOP_OLD)
def pairs(decl, head):
    return [(D_OLD, "@@D@@"), (HEAD_OLD, head), (MID_OLD, REST[0]), (LOOP_OLD, REST[1]), ("@@D@@", decl)]
OLD = "@@never@@"
def GEN():
    rng = random.Random(4407)
    seen = set()
    while len(seen) < 6000:
        decl, head = variant(rng)
        k = decl + "\n\n" + head
        if k in seen: continue
        seen.add(k)
        yield k, pairs(decl, head)
