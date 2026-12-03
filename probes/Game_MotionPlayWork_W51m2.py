"""Wave 51 (M1): fn_8041DBD4 - coalesced copies near the rotations (StackTop(), NULL-matrix wrappers)."""
P1 = "                    fn_8040C148(&s_matrices[index], fn_80411700(lbl_805F13A8));\n                    s_rootSet[index] = 1;\n                }\n                continue;"
P1n = P1.replace("fn_80411700(lbl_805F13A8)", "StackTop()")
P2 = "                fn_8040C148(&matrix, fn_80411700(lbl_805F13A8));\n                src = &matrix;"
P2n = P2.replace("fn_80411700(lbl_805F13A8)", "StackTop()")
S1 = "                    fn_8040B6F8(TopMatrix());\n                    ROTATE_ZYX(x, y, z);\n                    fn_8040C148(&s_matrices[index]"
S2 = "                fn_8040B6F8(TopMatrix());\n                ROTATE_ZYX(x, y, z);\n                fn_8040C148(&matrix, fn_80411700"
A1 = "/* Blended rotation channel: blends the Euler rotations of the layers as matrices. */\n"
NW = """inline Mtx34f *CurM(Mtx34f *m) { return m; }
inline void UnitM(Mtx34f *m) { if (!m) { m = &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]; } fn_8040B6F8(m); }
inline void RotZM(Mtx34f *m, int a) { if (!m) { m = &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]; } fn_8040B80C(m, 6.2831855f * (s32)(u16)(a) / 65536.0f); }
inline void RotYM(Mtx34f *m, int a) { if (!m) { m = &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]; } fn_8040B848(m, 6.2831855f * (s32)(u16)(a) / 65536.0f); }
inline void RotXM(Mtx34f *m, int a) { if (!m) { m = &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]; } fn_8040B884(m, 6.2831855f * (s32)(u16)(a) / 65536.0f); }
"""
NWc = "UnitM(0);\n                if (z) { RotZM(0, z); } if (y) { RotYM(0, y); } if (x) { RotXM(0, x); }"
def nw(s):
    return (s, s.replace("fn_8040B6F8(TopMatrix());\n                    ROTATE_ZYX(x, y, z);", NWc).replace("fn_8040B6F8(TopMatrix());\n                ROTATE_ZYX(x, y, z);", NWc))
REPL = {
    "st1": [(P1, P1n)],
    "st2": [(P2, P2n)],
    "st12": [(P1, P1n), (P2, P2n)],
    "nw": [(A1, NW + A1), nw(S1), nw(S2)],
    "nw1": [(A1, NW + A1), nw(S1)],
    "nw2": [(A1, NW + A1), nw(S2)],
    "nw_st12": [(A1, NW + A1), nw(S1), nw(S2), (P1, P1n), (P2, P2n)],
}
SCORE = ["fn_8041DBD4"]
