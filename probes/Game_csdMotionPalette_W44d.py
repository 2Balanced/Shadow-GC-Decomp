"""Wave 44: InitTextCast after W44c (n and the vertex index counted in each branch): the remaining
register order, the buffer size's operand order, the pattern width and the lead byte."""
SCORE = ["InitTextCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv"]
SZ = ("len * 0xA0 + len * 4", "len * 4 + len * 0xA0")
ID = [("    const u8 *p = (const u8 *)text;\n", "    s32 i;\n    const u8 *p = (const u8 *)text;\n"), ("    for (s32 i = 0; i < len; i++) {\n        u8 c = *p;", "    for (i = 0; i < len; i++) {\n        u8 c = *p;")]
X1 = [("            float x1 = size->m_x * (pat->m_uv[1].m_x - pat->m_uv[0].m_x) + x0;\n", "            float pw = size->m_x * (pat->m_uv[1].m_x - pat->m_uv[0].m_x);\n            float x1 = pw + x0;\n")]
FI = [("    SFont *f = &fonts->m_fonts[FindIndex(fonts->m_names, fonts->m_count, font)];\n", "    s32 fontIndex = FindIndex(fonts->m_names, fonts->m_count, font);\n    SFont *f = &fonts->m_fonts[fontIndex];\n")]
REPL = {
    "base": [],
    "sz": [SZ],
    "i_decl": ID,
    "x1": X1,
    "fi": FI,
    "all4": [SZ] + ID + X1 + FI,
}
