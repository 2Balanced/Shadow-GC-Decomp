"""Wave 51 (M7): InitTextCast textured branch after v0101 (W51h): the size_y * dy product as a local (colsim: v81 -> 32.5..36.5)."""
SCORE = ["InitTextCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv"]
PW = "            float pw = size->m_x * (pat->m_uv[1].m_x - pat->m_uv[0].m_x);\n"
SC = "            float scale = size->m_y * (pat->m_uv[1].m_y - pat->m_uv[0].m_y) / height;\n"
SY = "            float sy = size->m_y * (pat->m_uv[1].m_y - pat->m_uv[0].m_y);\n"
SC2 = "            float scale = sy / height;\n"
REPL = {
    "base": [],
    "sy_pw_sc": [(PW + SC, SY + PW + SC2)],
    "pw_sy_sc": [(PW + SC, PW + SY + SC2)],
    "sy_sc_pw": [(PW + SC, SY + SC2 + PW)],
    "pw_sc_sy": [(PW + SC, PW + "            float sy;\n            float scale;\n" + SY.replace("float ", "") + SC2.replace("float ", ""))],
    "sc_pw_sy": [(PW + SC, "            float scale;\n" + PW + SY + SC2.replace("float ", ""))],
}
