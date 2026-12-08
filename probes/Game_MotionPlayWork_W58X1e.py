"""Wave 58 (X1): ROTATE_ZYX as an inline function instead of a macro (its parameters become
copies of x, y, z: coalesced nodes that add degree).  Scored on the two open users and on the
four matched users of the macro.
Result: every parameter type (int, s32, s16, u16) adds two constants (@N count +2) and changes
the code of all users (fn_8041DBD4 196 rows, fn_8041ED8C 137, the matched users 79-116); used in
one function only it still renames the constants. Not kept."""
FNS = ["fn_8041DBD4", "fn_8041ED8C", "fn_8041FD70", "fn_8041FB4C", "fn_8041F7D0", "fn_8041E480"]
SRC = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()
ANCH = "\n// DEFINITIONS\n"
def inl(t, ret="void"):
    body = ("{ if (z) { ROT(fn_8040B80C, z); } if (y) { ROT(fn_8040B848, y); } "
            "if (x) { ROT(fn_8040B884, x); } }")
    return "\ninline %s RotateZYX(%s x, %s y, %s z) %s\n" % (ret, t, t, t, body)
def fn(name):
    a = SRC.index('extern "C" void %s(void *data) {' % name)
    return SRC[a:SRC.index("\n}\n", a) + 3]
def use(t, names):
    out = [(ANCH, inl(t) + ANCH)]
    for n in names:
        F = fn(n)
        out.append((F, F.replace("ROTATE_ZYX(x, y, z);", "RotateZYX(x, y, z);")))
    return out
ALL = ["fn_8041DBD4", "fn_8041ED8C", "fn_8041FD70", "fn_8041FB4C", "fn_8041F7D0", "fn_8041E480"]
V = {
    "int_all": use("int", ALL),
    "s32_all": use("s32", ALL),
    "s16_all": use("s16", ALL),
    "u16_all": use("u16", ALL),
    "int_D": use("int", ["fn_8041DBD4"]),
    "int_E": use("int", ["fn_8041ED8C"]),
}
