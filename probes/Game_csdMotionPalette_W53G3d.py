"""Wave 53 (G3): in-place sy/pw with pw computed first; dy through inline parameters."""
SCORE = ["InitTextCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv"]
NL = chr(10)
OLD = ("            float sy = size->m_y * (pat->m_uv[1].m_y - pat->m_uv[0].m_y);" + NL +
       "            float scale = sy / height;" + NL +
       "            float pw = size->m_x * (pat->m_uv[1].m_x - pat->m_uv[0].m_x);" + NL)
I = "            "
def L(*xs):
    return "".join(I + x + NL for x in xs)
ANCH = "/* Builds the quads of a text cast from its string and font. */"
INL = ("inline float SubA(float hi, float lo) {" + NL + "    lo = hi - lo;" + NL + "    return lo;" + NL + "}" + NL +
       "inline float SubB(float hi, float lo) {" + NL + "    hi -= lo;" + NL + "    return hi;" + NL + "}" + NL)
V = {
 "d1": L("float pw = size->m_x;", "pw *= pat->m_uv[1].m_x - pat->m_uv[0].m_x;", "float sy = size->m_y;", "sy *= pat->m_uv[1].m_y - pat->m_uv[0].m_y;", "float scale = sy / height;"),
 "d2": L("float pw;", "float sy;", "pw = size->m_x;", "pw *= pat->m_uv[1].m_x - pat->m_uv[0].m_x;", "sy = size->m_y;", "sy *= pat->m_uv[1].m_y - pat->m_uv[0].m_y;", "float scale = sy / height;"),
 "d3": L("float pw;", "float sy = size->m_y;", "pw = size->m_x;", "pw *= pat->m_uv[1].m_x - pat->m_uv[0].m_x;", "sy *= pat->m_uv[1].m_y - pat->m_uv[0].m_y;", "float scale = sy / height;"),
 "d4": L("float pw;", "float sy = size->m_y;", "sy *= SubA(pat->m_uv[1].m_y, pat->m_uv[0].m_y);", "float scale = sy / height;",
         "pw = size->m_x;", "pw *= pat->m_uv[1].m_x - pat->m_uv[0].m_x;"),
 "d5": L("float pw;", "float sy = size->m_y;", "sy *= SubB(pat->m_uv[1].m_y, pat->m_uv[0].m_y);", "float scale = sy / height;",
         "pw = size->m_x;", "pw *= pat->m_uv[1].m_x - pat->m_uv[0].m_x;"),
 "d6": L("float pw;", "float sy = size->m_y;", "float dx = pat->m_uv[1].m_x - pat->m_uv[0].m_x;", "sy *= pat->m_uv[1].m_y - pat->m_uv[0].m_y;", "float scale = sy / height;",
         "pw = size->m_x;", "pw *= dx;"),
}
REPL = {k: [(OLD, v), (ANCH, INL + ANCH)] for k, v in V.items()}
