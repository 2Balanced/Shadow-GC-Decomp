"""Wave 51 (M1): fn_8041DBD4 on top of W51m2's nw_st12 (NULL-matrix rotation wrappers + StackTop())."""
exec(open("probes/Game_MotionPlayWork_W51m2.py").read())
BASE = REPL["nw_st12"]
E1 = "    fn_8040C244(lbl_805F13A8);\n    fn_8040BAC4(TopMatrix(), &result);\n}\n\n/* Blended scale channel"
MULW = "inline void MulM(Mtx34f *m, Mtx34f *b) { if (!m) { m = &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]; } fn_8040BAC4(m, b); }\n"
CONV = "inline int RadToAng(float r) { return 65536.0f * r / 6.2831855f; }\n"
CV = [("            x = 65536.0f * angles->x / 6.2831855f;\n            y = 65536.0f * angles->y / 6.2831855f;\n            z = 65536.0f * angles->z / 6.2831855f;\n            if (s_isParent",
       "            x = RadToAng(angles->x);\n            y = RadToAng(angles->y);\n            z = RadToAng(angles->z);\n            if (s_isParent")]
T1 = "                if (m == 0) {\n                    fn_8041116C(dst, &target->m_matrix);"
REPL = {
    "b": BASE,
    "mul": BASE + [(A1, MULW + A1), (E1, E1.replace("fn_8040BAC4(TopMatrix(), &result)", "MulM(0, &result)"))],
    "conv": BASE + [(A1, CONV + A1)] + CV,
    "unitP": BASE + [("    fn_8040C204(lbl_805F13A8);\n    do {", "    fn_8040C204(lbl_805F13A8);\n    do {")],
    "mul_conv": BASE + [(A1, MULW + CONV + A1), (E1, E1.replace("fn_8040BAC4(TopMatrix(), &result)", "MulM(0, &result)"))] + CV,
}
SCORE = ["fn_8041DBD4"]
