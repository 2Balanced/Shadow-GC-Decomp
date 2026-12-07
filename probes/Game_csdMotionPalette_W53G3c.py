"""Wave 53 (G3): pw ahead of sy (in-place updates); dy's subtraction created after the x loads."""
SCORE = ["InitTextCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv"]
NL = chr(10)
OLD = ("            float sy = size->m_y * (pat->m_uv[1].m_y - pat->m_uv[0].m_y);" + NL +
       "            float scale = sy / height;" + NL +
       "            float pw = size->m_x * (pat->m_uv[1].m_x - pat->m_uv[0].m_x);" + NL)
I = "            "
def L(*xs):
    return "".join(I + x + NL for x in xs)
V = {
 "c1": L("float pw;", "float sy = size->m_y;", "float y1 = pat->m_uv[1].m_y;", "float y0 = pat->m_uv[0].m_y;",
         "float x1 = pat->m_uv[1].m_x;", "float x0 = pat->m_uv[0].m_x;", "sy *= y1 - y0;", "float scale = sy / height;",
         "pw = size->m_x;", "pw *= x1 - x0;"),
 "c2": L("float pw;", "float sy = size->m_y;", "float y1 = pat->m_uv[1].m_y;", "float y0 = pat->m_uv[0].m_y;",
         "float x1 = pat->m_uv[1].m_x;", "float x0 = pat->m_uv[0].m_x;", "sy *= y1 - y0;",
         "pw = size->m_x;", "pw *= x1 - x0;", "float scale = sy / height;"),
 "c3": L("float pw;", "float sy;", "float y1 = pat->m_uv[1].m_y;", "float y0 = pat->m_uv[0].m_y;",
         "float x1 = pat->m_uv[1].m_x;", "float x0 = pat->m_uv[0].m_x;", "sy = size->m_y;", "sy *= y1 - y0;", "float scale = sy / height;",
         "pw = size->m_x;", "pw *= x1 - x0;"),
 "c4": L("float pw;", "float sy = size->m_y;", "float y1 = pat->m_uv[1].m_y;", "float y0 = pat->m_uv[0].m_y;",
         "float x1 = pat->m_uv[1].m_x;", "sy *= y1 - y0;", "float scale = sy / height;",
         "pw = size->m_x;", "pw *= x1 - pat->m_uv[0].m_x;"),
 "c5": L("float pw;", "float sy = size->m_y;", "float y0 = pat->m_uv[0].m_y;",
         "float x0 = pat->m_uv[0].m_x;", "sy *= pat->m_uv[1].m_y - y0;", "float scale = sy / height;",
         "pw = size->m_x;", "pw *= pat->m_uv[1].m_x - x0;"),
 "c6": L("float pw;", "float sy = size->m_y;", "float x1 = pat->m_uv[1].m_x;", "float x0 = pat->m_uv[0].m_x;",
         "sy *= pat->m_uv[1].m_y - pat->m_uv[0].m_y;", "float scale = sy / height;",
         "pw = size->m_x;", "pw *= x1 - x0;"),
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
