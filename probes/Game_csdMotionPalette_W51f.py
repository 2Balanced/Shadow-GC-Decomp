"""Wave 51 (M7): InitTextCast textured branch: order of pw / x1 / scale (after novt, W51c)."""
SCORE = ["InitTextCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv"]
PW = "            float pw = size->m_x * (pat->m_uv[1].m_x - pat->m_uv[0].m_x);\n"
X1 = "            float x1 = pw + x0;\n"
SC = "            float scale = size->m_y * (pat->m_uv[1].m_y - pat->m_uv[0].m_y) / height;\n"
Q2 = "            q[2].m_pos.m_x = x1;\n"
Q3 = "            q[3].m_pos.m_x = x1;\n"
REPL = {
    "base": [],
    "nox1": [(X1, ""), (Q2, "            q[2].m_pos.m_x = pw + x0;\n"), (Q3, "            q[3].m_pos.m_x = pw + x0;\n")],
    "sc_first": [(PW + X1 + SC, SC + PW + X1)],
    "sc_mid": [(PW + X1 + SC, PW + SC + X1)],
    "sc_first_nox1": [(PW + X1 + SC, SC + PW), (Q2, "            q[2].m_pos.m_x = pw + x0;\n"), (Q3, "            q[3].m_pos.m_x = pw + x0;\n")],
    "nopw": [(PW + X1, "            float x1 = size->m_x * (pat->m_uv[1].m_x - pat->m_uv[0].m_x) + x0;\n")],
    "x1_late": [(X1, ""), (Q2, "            float x1 = pw + x0;\n" + Q2)],
    "x1_late_sc_first": [(PW + X1 + SC, SC + PW), (Q2, "            float x1 = pw + x0;\n" + Q2)],
    "x0_late": [("            float x0 = info->m_corners[0].m_x + x;\n            float pw", "            float pw"), (X1, "            float x0 = info->m_corners[0].m_x + x;\n" + X1)],
}
