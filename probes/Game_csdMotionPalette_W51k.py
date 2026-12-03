"""Wave 51 (M7): InitTextCast textured branch after sy_sc_pw (W51i): product operand orders."""
SCORE = ["InitTextCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv"]
SY = ("size->m_y * (pat->m_uv[1].m_y - pat->m_uv[0].m_y)", "(pat->m_uv[1].m_y - pat->m_uv[0].m_y) * size->m_y")
PW = ("size->m_x * (pat->m_uv[1].m_x - pat->m_uv[0].m_x)", "(pat->m_uv[1].m_x - pat->m_uv[0].m_x) * size->m_x")
DY = "            float dy = pat->m_uv[1].m_y - pat->m_uv[0].m_y;\n"
REPL = {
    "base": [],
    "sy_sw": [SY],
    "pw_sw": [PW],
    "both_sw": [SY, PW],
}
