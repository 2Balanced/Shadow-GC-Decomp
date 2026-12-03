"""Wave 51 (M7): InitTextCast final loop, after novt (W51c): q*4 as a local declared between q and k (colsim: v171 -> 36.5)."""
SCORE = ["InitTextCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv"]
FL = "    for (s32 q = 0; q < n; q++) {\n        for (s32 k = 0; k < 4; k++) {\n"
E = "[q * 4 + k]"
REPL = {
    "base": [],
    "q4": [(FL, "    for (s32 q = 0; q < n; q++) {\n        s32 q4 = q * 4;\n        for (s32 k = 0; k < 4; k++) {\n"), (E, "[q4 + k]")],
    "q4_kfirst": [(FL, "    for (s32 q = 0; q < n; q++) {\n        s32 q4 = q * 4;\n        for (s32 k = 0; k < 4; k++) {\n"), (E, "[k + q4]")],
    "j": [(FL, "    s32 j = 0;\n    for (s32 q = 0; q < n; q++, j += 4) {\n        for (s32 k = 0; k < 4; k++) {\n"), (E, "[j + k]")],
    "j2": [(FL, "    s32 q;\n    s32 j;\n    for (q = 0, j = 0; q < n; q++, j += 4) {\n        for (s32 k = 0; k < 4; k++) {\n"), (E, "[j + k]")],
    "j3": [(FL, "    s32 q;\n    s32 j = 0;\n    for (q = 0; q < n; q++) {\n        for (s32 k = 0; k < 4; k++) {\n"), (E, "[j + k]"), ("            ((SVertexT *)cast->m_transformed)[j + k].m_color = -1;\n        }\n", "            ((SVertexT *)cast->m_transformed)[j + k].m_color = -1;\n        }\n        j += 4;\n")],
}
Q4 = (FL, "    for (s32 q = 0; q < n; q++) {\n        s32 q4 = q * 4;\n        for (s32 k = 0; k < 4; k++) {\n")
B1 = """            v[q4 + k].m_pos.m_x += offset;
            ScaleCorner(&v[q4 + k].m_pos.m_x, &v[q4 + k].m_pos.m_y);
"""
REPL.update({
    
    "q4_vtin": [Q4, (E, "[q4 + k]"), ("            v[q4 + k].m_pos.m_x += offset;\n", "            SVertexT *vt = &v[q4 + k];\n            vt->m_pos.m_x += offset;\n")],
    "q4_vtin2": [Q4, (E, "[q4 + k]"), ("            v[q4 + k].m_pos.m_x += offset;\n            ScaleCorner(&v[q4 + k].m_pos.m_x, &v[q4 + k].m_pos.m_y);\n", "            SVertexT *vt = &v[q4 + k];\n            vt->m_pos.m_x += offset;\n            ScaleCorner(&vt->m_pos.m_x, &vt->m_pos.m_y);\n")],
    "q4_vtall": [Q4, ("            v[q * 4 + k].m_pos.m_x += offset;\n            ScaleCorner(&v[q * 4 + k].m_pos.m_x, &v[q * 4 + k].m_pos.m_y);\n", "            SVertexT *vt = &v[q4 + k];\n            vt->m_pos.m_x += offset;\n            ScaleCorner(&vt->m_pos.m_x, &vt->m_pos.m_y);\n"), ("= v[q * 4 + k].m_uv", "= vt->m_uv"), (E, "[q4 + k]")],
})
