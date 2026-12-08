"""Wave 58 (X1): fn_8041DBD4 and fn_8041ED8C with the three angles in a local array (the
optimizer's array => register transform numbers them as its own registers).
Result: three temporaries more than retail's count (@N +3) and more rows (fn_8041DBD4 35 -> 41,
fn_8041ED8C 61 -> 74) wherever the array is declared. Not kept."""
FNS = ["fn_8041DBD4", "fn_8041ED8C"]
SRC = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()
def fn(name):
    a = SRC.index('extern "C" void %s(void *data) {' % name)
    return SRC[a:SRC.index("\n}\n", a) + 3]
D = fn("fn_8041DBD4")
E = fn("fn_8041ED8C")
def arr(F, decl_old, decl_new):
    F2 = F.replace(decl_old, decl_new, 1)
    for i, c in enumerate("xyz"):
        F2 = F2.replace("%s = 65536.0f * angles->%s" % (c, c), "a[%d] = 65536.0f * angles->%s" % (i, c))
    F2 = F2.replace("ROTATE_ZYX(x, y, z);", "ROTATE_ZYX(a[0], a[1], a[2]);")
    return F2
V = {
    "D_arr_y": [(D, arr(D, "    int y;\n", "    int a[3];\n").replace("    int x;\n", "").replace("    int z;\n", ""))],
    "D_arr_x": [(D, arr(D, "    int x;\n", "    int a[3];\n").replace("    int y;\n", "").replace("    int z;\n", ""))],
    "D_arr_z": [(D, arr(D, "    int z;\n", "    int a[3];\n").replace("    int x;\n", "").replace("    int y;\n", ""))],
    "D_arr_last": [(D, arr(D, "    Vec3f *angles;\n", "    Vec3f *angles;\n    int a[3];\n").replace("    int x;\n", "").replace("    int y;\n", "").replace("    int z;\n", ""))],
    "E_arr_y": [(E, arr(E, "    int y;\n", "    int a[3];\n").replace("    int x;\n", "").replace("    int z;\n", ""))],
    "E_arr_x": [(E, arr(E, "    int x;\n", "    int a[3];\n").replace("    int y;\n", "").replace("    int z;\n", ""))],
    "E_arr_first": [(E, arr(E, "    int n;\n", "    int a[3];\n    int n;\n").replace("    int x;\n", "").replace("    int y;\n", "").replace("    int z;\n", ""))],
}
