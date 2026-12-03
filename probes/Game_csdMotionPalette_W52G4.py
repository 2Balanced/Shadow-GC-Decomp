"""Wave 52 (G4): InitTextCast's textured branch; the float values as webs of reused variables."""
SCORE = ["InitTextCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv"]
NL = chr(10)
OLD = ("            float sy = size->m_y * (pat->m_uv[1].m_y - pat->m_uv[0].m_y);" + NL +
       "            float scale = sy / height;" + NL +
       "            float pw = size->m_x * (pat->m_uv[1].m_x - pat->m_uv[0].m_x);" + NL)
I = "            "
V = {
 "t1": I + "float t = pat->m_uv[1].m_y - pat->m_uv[0].m_y;" + NL + I + "float sy = size->m_y * t;" + NL + I + "float scale = sy / height;" + NL + I + "t = pat->m_uv[1].m_x - pat->m_uv[0].m_x;" + NL + I + "float pw = size->m_x * t;" + NL,
 "t2": I + "float sy = size->m_y * (pat->m_uv[1].m_y - pat->m_uv[0].m_y);" + NL + I + "float scale = sy / height;" + NL + I + "sy = size->m_x * (pat->m_uv[1].m_x - pat->m_uv[0].m_x);" + NL + I + "float pw = sy;" + NL,
 "t3": I + "float pw = pat->m_uv[1].m_y - pat->m_uv[0].m_y;" + NL + I + "float sy = size->m_y * pw;" + NL + I + "float scale = sy / height;" + NL + I + "pw = size->m_x * (pat->m_uv[1].m_x - pat->m_uv[0].m_x);" + NL,
 "t4": I + "float sy = pat->m_uv[1].m_y - pat->m_uv[0].m_y;" + NL + I + "sy = size->m_y * sy;" + NL + I + "float scale = sy / height;" + NL + I + "float pw = size->m_x * (pat->m_uv[1].m_x - pat->m_uv[0].m_x);" + NL,
 "t5": I + "float scale = pat->m_uv[1].m_y - pat->m_uv[0].m_y;" + NL + I + "float sy = size->m_y * scale;" + NL + I + "scale = sy / height;" + NL + I + "float pw = size->m_x * (pat->m_uv[1].m_x - pat->m_uv[0].m_x);" + NL,
 "t6": I + "float pw = pat->m_uv[1].m_x - pat->m_uv[0].m_x;" + NL + I + "float sy = size->m_y * (pat->m_uv[1].m_y - pat->m_uv[0].m_y);" + NL + I + "float scale = sy / height;" + NL + I + "pw = size->m_x * pw;" + NL,
 "t7": I + "float scale = size->m_y * (pat->m_uv[1].m_y - pat->m_uv[0].m_y);" + NL + I + "float sy = scale;" + NL + I + "scale = sy / height;" + NL + I + "float pw = size->m_x * (pat->m_uv[1].m_x - pat->m_uv[0].m_x);" + NL,
 "t8": I + "float sy = size->m_y * (pat->m_uv[1].m_y - pat->m_uv[0].m_y);" + NL + I + "float scale = sy;" + NL + I + "scale /= height;" + NL + I + "float pw = size->m_x * (pat->m_uv[1].m_x - pat->m_uv[0].m_x);" + NL,
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
