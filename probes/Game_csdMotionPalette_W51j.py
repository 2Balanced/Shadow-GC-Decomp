"""Wave 51 (M7): InitTextCast textured branch after sy_sc_pw (W51i): pw computed before sy, declarations kept (colsim: v76 -> 80.5+)."""
SCORE = ["InitTextCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv"]
OLD = """            float sy = size->m_y * (pat->m_uv[1].m_y - pat->m_uv[0].m_y);
            float scale = sy / height;
            float pw = size->m_x * (pat->m_uv[1].m_x - pat->m_uv[0].m_x);
"""
SY = "sy = size->m_y * (pat->m_uv[1].m_y - pat->m_uv[0].m_y);\n"
SC = "scale = sy / height;\n"
PW = "pw = size->m_x * (pat->m_uv[1].m_x - pat->m_uv[0].m_x);\n"
I = "            "
REPL = {
    "base": [],
    "a": [(OLD, I + "float sy;\n" + I + "float scale;\n" + I + "float pw = " + PW[5:] + I + SY + I + SC)],
    "b": [(OLD, I + "float sy;\n" + I + "float scale;\n" + I + "float pw;\n" + I + PW + I + SY + I + SC)],
    "c": [(OLD, I + "float sy;\n" + I + "float scale;\n" + I + "float pw;\n" + I + SY + I + PW + I + SC)],
    "d": [(OLD, I + "float sy;\n" + I + "float scale;\n" + I + "float pw;\n" + I + SY + I + SC + I + PW)],
    "e": [(OLD, I + "float dx = pat->m_uv[1].m_x - pat->m_uv[0].m_x;\n" + I + "float sy = size->m_y * (pat->m_uv[1].m_y - pat->m_uv[0].m_y);\n" + I + SC.replace("scale", "float scale", 1) + I + "float pw = size->m_x * dx;\n")],
    "f": [(OLD, OLD.replace("(pat->m_uv[1].m_y - pat->m_uv[0].m_y)", "(-pat->m_uv[0].m_y + pat->m_uv[1].m_y)"))],
}
