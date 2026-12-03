"""Wave 51 (M7): InitTextCast final loop, after novt (W51c): a hand-stepped q*4 counter declared between q and k."""
SCORE = ["InitTextCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv"]
FL = "    for (s32 q = 0; q < n; q++) {\n        for (s32 k = 0; k < 4; k++) {\n"
E = "[q * 4 + k]"
END = "            ((SVertexT *)cast->m_transformed)[j + k].m_color = -1;\n        }\n"
def v(decl, init_in_for, idx="[j + k]", step="        j += 4;\n"):
    r = [(FL, decl)] + [(E, idx)] * 8
    r.append((END, END + step))
    return r
REPL = {
    "base": [],
    "j_a": v("    s32 q;\n    s32 j = 0;\n    for (q = 0; q < n; q++) {\n        for (s32 k = 0; k < 4; k++) {\n", 0),
    "j_b": v("    s32 j = 0;\n    for (s32 q = 0; q < n; q++) {\n        for (s32 k = 0; k < 4; k++) {\n", 0),
    "j_c": v("    s32 q;\n    s32 j;\n    s32 k;\n    for (q = 0, j = 0; q < n; q++) {\n        for (k = 0; k < 4; k++) {\n", 0),
    "j_d": v("    s32 q;\n    s32 j;\n    s32 k;\n    j = 0;\n    for (q = 0; q < n; q++) {\n        for (k = 0; k < 4; k++) {\n", 0),
    "j_e": v("    s32 q;\n    s32 j = 0;\n    for (q = 0; q < n; q++) {\n        for (s32 k = 0; k < 4; k++) {\n", 0, "[k + j]"),
}
