"""Wave 51 (M1): fn_8041DBD4's allocation. Retail spill-picks target first (the graph is stuck),
so its long values must have more neighbours: try the rotations as inline functions (their
parameters are coalesced copies, neighbours of everything live across them)."""
S1 = "                    ROTATE_ZYX(x, y, z);\n                    fn_8040C148(&s_matrices[index]"
S2 = "                ROTATE_ZYX(x, y, z);\n                fn_8040C148(&matrix, fn_80411700"
A1 = "/* Blended rotation channel: blends the Euler rotations of the layers as matrices. */\n"

def site(new):
    return [(S1, S1.replace("ROTATE_ZYX(x, y, z);", new)), (S2, S2.replace("ROTATE_ZYX(x, y, z);", new))]

ZYX_I = """inline void RotZYXi(int x, int y, int z) {
    if (z) { fn_8040B80C(&lbl_805F13A8->m_matrices[lbl_805F13A8->m_top], 6.2831855f * (s32)(u16)(z) / 65536.0f); }
    if (y) { fn_8040B848(&lbl_805F13A8->m_matrices[lbl_805F13A8->m_top], 6.2831855f * (s32)(u16)(y) / 65536.0f); }
    if (x) { fn_8040B884(&lbl_805F13A8->m_matrices[lbl_805F13A8->m_top], 6.2831855f * (s32)(u16)(x) / 65536.0f); }
}
"""
ZYX_M = """inline void RotZYXm(int x, int y, int z) {
    Mtx34f *m;
    if (z) { m = &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]; fn_8040B80C(m, 6.2831855f * (s32)(u16)(z) / 65536.0f); }
    if (y) { m = &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]; fn_8040B848(m, 6.2831855f * (s32)(u16)(y) / 65536.0f); }
    if (x) { m = &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]; fn_8040B884(m, 6.2831855f * (s32)(u16)(x) / 65536.0f); }
}
"""
AX = """inline void RotZa(int a) { Mtx34f *m = &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]; fn_8040B80C(m, 6.2831855f * (s32)(u16)(a) / 65536.0f); }
inline void RotYa(int a) { Mtx34f *m = &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]; fn_8040B848(m, 6.2831855f * (s32)(u16)(a) / 65536.0f); }
inline void RotXa(int a) { Mtx34f *m = &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]; fn_8040B884(m, 6.2831855f * (s32)(u16)(a) / 65536.0f); }
"""
AXc = "if (z) { RotZa(z); } if (y) { RotYa(y); } if (x) { RotXa(x); }"
CONV = "inline int RadToAng(float r) { return 65536.0f * r / 6.2831855f; }\n"
CV = [("            x = 65536.0f * angles->x / 6.2831855f;\n            y = 65536.0f * angles->y / 6.2831855f;\n            z = 65536.0f * angles->z / 6.2831855f;\n            if (s_isParent",
       "            x = RadToAng(angles->x);\n            y = RadToAng(angles->y);\n            z = RadToAng(angles->z);\n            if (s_isParent")]
REPL = {
    "zyx_i": [(A1, ZYX_I + A1)] + site("RotZYXi(x, y, z);"),
    "zyx_m": [(A1, ZYX_M + A1)] + site("RotZYXm(x, y, z);"),
    "axis": [(A1, AX + A1)] + site(AXc),
    "conv": [(A1, CONV + A1)] + CV,
    "conv_zyx_i": [(A1, CONV + ZYX_I + A1)] + CV + site("RotZYXi(x, y, z);"),
    "conv_axis": [(A1, CONV + AX + A1)] + CV + site(AXc),
    "base": [(A1, A1)],
}
SCORE = ["fn_8041DBD4"]
