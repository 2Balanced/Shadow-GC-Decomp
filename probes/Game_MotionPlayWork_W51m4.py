"""Wave 51 (M1): fn_8041ED8C with the NULL-matrix wrappers and StackTop() that moved fn_8041DBD4."""
A0 = "/* Blended rotation channel of a root frame: rotates the layer matrices, then blends them. */\n"
NW = """inline void UnitN(Mtx34f *m) { if (!m) { m = &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]; } fn_8040B6F8(m); }
inline void RotZN(Mtx34f *m, int a) { if (!m) { m = &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]; } fn_8040B80C(m, 6.2831855f * (s32)(u16)(a) / 65536.0f); }
inline void RotYN(Mtx34f *m, int a) { if (!m) { m = &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]; } fn_8040B848(m, 6.2831855f * (s32)(u16)(a) / 65536.0f); }
inline void RotXN(Mtx34f *m, int a) { if (!m) { m = &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]; } fn_8040B884(m, 6.2831855f * (s32)(u16)(a) / 65536.0f); }
inline void MulN(Mtx34f *m, Mtx34f *b) { if (!m) { m = &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]; } fn_8040BAC4(m, b); }
"""
R0 = "        z = 65536.0f * angles->z / 6.2831855f;\n        ROTATE_ZYX(x, y, z);\n        fn_8040C148(&lbl_805E12E0[n]"
R1 = R0.replace("ROTATE_ZYX(x, y, z);", "if (z) { RotZN(0, z); } if (y) { RotYN(0, y); } if (x) { RotXN(0, x); }")
L1 = "            fn_8040C148(fn_80411700(lbl_805F13A8), &lbl_805E12E0[4]);\n            fn_8040BAC4(TopMatrix(), &matrix);\n            fn_8040C148(&lbl_805E12E0[4], fn_80411700(lbl_805F13A8));\n        }\n        fn_8040C148(fn_80411700(lbl_805F13A8), &lbl_805E12E0[n]);"
L1s = L1.replace("fn_80411700(lbl_805F13A8)", "StackTop()")
L1m = L1.replace("fn_8040BAC4(TopMatrix(), &matrix)", "MulN(0, &matrix)")
L1sm = L1s.replace("fn_8040BAC4(TopMatrix(), &matrix)", "MulN(0, &matrix)")
L2 = "        fn_8040C148(&lbl_805E12E0[n], fn_80411700(lbl_805F13A8));\n    }\n    do {"
L2s = L2.replace("fn_80411700(lbl_805F13A8)", "StackTop()")
H = (A0, NW + A0)
REPL = {
    "rot": [H, (R0, R1)],
    "rot_l2": [H, (R0, R1), (L2, L2s)],
    "rot_l1": [H, (R0, R1), (L1, L1s)],
    "rot_l12": [H, (R0, R1), (L1, L1s), (L2, L2s)],
    "rot_l12m": [H, (R0, R1), (L1, L1sm), (L2, L2s)],
    "rot_m": [H, (R0, R1), (L1, L1m)],
    "l12": [H, (L1, L1s), (L2, L2s)],
    "l2": [H, (L2, L2s)],
}
SCORE = ["fn_8041ED8C"]
