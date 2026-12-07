"""Wave 53 (G3): pw declared ahead of sy (both in-place updates), and dy's kinds."""
SCORE = ["InitTextCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv"]
NL = chr(10)
OLD = ("            float sy = size->m_y * (pat->m_uv[1].m_y - pat->m_uv[0].m_y);" + NL +
       "            float scale = sy / height;" + NL +
       "            float pw = size->m_x * (pat->m_uv[1].m_x - pat->m_uv[0].m_x);" + NL)
I = "            "
def L(*xs):
    return "".join(I + x + NL for x in xs)
ANCH = "/* Builds the quads of a text cast from its string and font. */"
INL = ("inline float SpanY(const SPattern *pat) {" + NL + "    float d = pat->m_uv[1].m_y - pat->m_uv[0].m_y;" + NL + "    return d;" + NL + "}" + NL +
       "inline float SpanY2(const SPattern *pat) {" + NL + "    return pat->m_uv[1].m_y - pat->m_uv[0].m_y;" + NL + "}" + NL +
       "inline float Sub(float a, float b) {" + NL + "    float d = a - b;" + NL + "    return d;" + NL + "}" + NL +
       "inline void MulSpan(float *v, const SPattern *pat) {" + NL + "    float d = pat->m_uv[1].m_y - pat->m_uv[0].m_y;" + NL + "    *v *= d;" + NL + "}" + NL)
V = {
 "b0": L("float pw;", "float sy = size->m_y;", "sy *= pat->m_uv[1].m_y - pat->m_uv[0].m_y;", "float scale = sy / height;",
         "pw = size->m_x;", "pw *= pat->m_uv[1].m_x - pat->m_uv[0].m_x;"),
 "b1": L("float pw;", "float sy = size->m_y;", "sy *= SpanY(pat);", "float scale = sy / height;",
         "pw = size->m_x;", "pw *= pat->m_uv[1].m_x - pat->m_uv[0].m_x;"),
 "b2": L("float pw;", "float sy = size->m_y;", "sy *= SpanY2(pat);", "float scale = sy / height;",
         "pw = size->m_x;", "pw *= pat->m_uv[1].m_x - pat->m_uv[0].m_x;"),
 "b3": L("float pw;", "float sy = size->m_y;", "sy *= Sub(pat->m_uv[1].m_y, pat->m_uv[0].m_y);", "float scale = sy / height;",
         "pw = size->m_x;", "pw *= pat->m_uv[1].m_x - pat->m_uv[0].m_x;"),
 "b4": L("float pw;", "float sy = size->m_y;", "MulSpan(&sy, pat);", "float scale = sy / height;",
         "pw = size->m_x;", "pw *= pat->m_uv[1].m_x - pat->m_uv[0].m_x;"),
 "b5": L("float pw;", "float sy = size->m_y;", "float dy = SpanY(pat);", "sy *= dy;", "float scale = sy / height;",
         "pw = size->m_x;", "pw *= pat->m_uv[1].m_x - pat->m_uv[0].m_x;"),
}
REPL = {k: [(OLD, v), (ANCH, INL + ANCH)] for k, v in V.items()}
