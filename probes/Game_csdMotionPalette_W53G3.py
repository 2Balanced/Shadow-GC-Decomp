"""Wave 53 (G3): InitTextCast's textured branch; size loads as in-place updated variables."""
SCORE = ["InitTextCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv"]
NL = chr(10)
OLD = ("            float sy = size->m_y * (pat->m_uv[1].m_y - pat->m_uv[0].m_y);" + NL +
       "            float scale = sy / height;" + NL +
       "            float pw = size->m_x * (pat->m_uv[1].m_x - pat->m_uv[0].m_x);" + NL)
I = "            "
def L(*xs):
    return "".join(I + x + NL for x in xs)
V = {
 "a1": L("float sy = size->m_y;", "sy *= pat->m_uv[1].m_y - pat->m_uv[0].m_y;", "float scale = sy / height;",
         "float pw = size->m_x;", "pw *= pat->m_uv[1].m_x - pat->m_uv[0].m_x;"),
 "a2": L("float sy = size->m_y;", "sy *= pat->m_uv[1].m_y - pat->m_uv[0].m_y;", "float scale = sy / height;",
         "float pw = size->m_x * (pat->m_uv[1].m_x - pat->m_uv[0].m_x);"),
 "a3": L("float sy = size->m_y * (pat->m_uv[1].m_y - pat->m_uv[0].m_y);", "float scale = sy / height;",
         "float pw = size->m_x;", "pw *= pat->m_uv[1].m_x - pat->m_uv[0].m_x;"),
 "a4": L("float sy = size->m_y;", "float pw = size->m_x;", "sy *= pat->m_uv[1].m_y - pat->m_uv[0].m_y;", "float scale = sy / height;",
         "pw *= pat->m_uv[1].m_x - pat->m_uv[0].m_x;"),
 "a5": L("float sy = size->m_y;", "sy *= pat->m_uv[1].m_y - pat->m_uv[0].m_y;", "sy /= height;", "float scale = sy;",
         "float pw = size->m_x;", "pw *= pat->m_uv[1].m_x - pat->m_uv[0].m_x;"),
 "a6": L("float scale = size->m_y;", "scale *= pat->m_uv[1].m_y - pat->m_uv[0].m_y;", "scale /= height;",
         "float pw = size->m_x;", "pw *= pat->m_uv[1].m_x - pat->m_uv[0].m_x;"),
 "a7": L("float scale = size->m_y;", "scale *= pat->m_uv[1].m_y - pat->m_uv[0].m_y;", "scale /= height;",
         "float pw = size->m_x * (pat->m_uv[1].m_x - pat->m_uv[0].m_x);"),
 "a8": L("float dx = pat->m_uv[1].m_x;", "dx -= pat->m_uv[0].m_x;", "float sy = size->m_y * (pat->m_uv[1].m_y - pat->m_uv[0].m_y);", "float scale = sy / height;",
         "float pw = size->m_x * dx;"),
 "a9": L("float sy = size->m_y * (pat->m_uv[1].m_y - pat->m_uv[0].m_y);", "float scale = sy / height;",
         "float dx = pat->m_uv[1].m_x;", "dx -= pat->m_uv[0].m_x;", "float pw = size->m_x * dx;"),
 "a10": L("float sy = size->m_y;", "sy *= pat->m_uv[1].m_y - pat->m_uv[0].m_y;", "float scale = sy / height;",
         "float dx = pat->m_uv[1].m_x;", "dx -= pat->m_uv[0].m_x;", "float pw = size->m_x;", "pw *= dx;"),
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
