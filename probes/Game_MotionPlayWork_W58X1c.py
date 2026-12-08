"""Wave 58 (X1): fn_8041DBD4, how many coalesced copies each rotation's matrix pointer makes:
FN(TopMatrix(), a) directly (no copy?) against the ROT macro's block local (one copy).
Result: the macro at both sites (same111) 35 rows; TopMatrix() passed directly at all six
rotations 134, only the else site's x 175 (the call is then made after the angle is converted).
colsim's copy model has zeros only for patterns that drop the copy at some sites and the
StackTop() copies, which the compiler cannot be given without changing the code. Not kept."""
FNS = ["fn_8041DBD4"]
SRC = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()
_a = SRC.index('extern "C" void fn_8041DBD4(void *data) {')
D = SRC[_a:SRC.index("\n}\n", _a) + 3]
FNM = {"z": "fn_8040B80C", "y": "fn_8040B848", "x": "fn_8040B884"}
def rot(v, k):
    a = "6.2831855f * (s32)(u16)(%s) / 65536.0f" % v
    if k == 0:
        return "if (%s) { %s(TopMatrix(), %s); } " % (v, FNM[v], a)
    return "if (%s) { Mtx34f *m = TopMatrix(); %s(m, %s); } " % (v, FNM[v], a)
def zyx(kz, ky, kx):
    return rot("z", kz) + rot("y", ky) + rot("x", kx)
P = "                    ROTATE_ZYX(x, y, z);\n"
E = "                ROTATE_ZYX(x, y, z);\n"
def var(p, e):
    s = D.replace(P, "                    " + zyx(*p) + "\n", 1).replace(E, "                " + zyx(*e) + "\n", 1)
    return [(D, s)]
V = {
    "same111": var((1, 1, 1), (1, 1, 1)),
    "all0": var((0, 0, 0), (0, 0, 0)),
    "else_x0": var((1, 1, 1), (1, 1, 0)),
}
