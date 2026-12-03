"""Wave 51 (M7): InitTextCast final loop without the vt local (colsim: the vertex pointer numbered above the offset temporary)."""
SCORE = ["InitTextCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv"]
OLD = """            vt = &v[q * 4 + k];
            vt->m_pos.m_x += offset;
            ScaleCorner(&vt->m_pos.m_x, &vt->m_pos.m_y);
            ((SVertexT *)cast->m_transformed)[q * 4 + k].m_uv.m_x = vt->m_uv.m_x;
            ((SVertexT *)cast->m_transformed)[q * 4 + k].m_uv.m_y = vt->m_uv.m_y;
"""
def body(e):
    return """            %s.m_pos.m_x += offset;
            ScaleCorner(&%s.m_pos.m_x, &%s.m_pos.m_y);
            ((SVertexT *)cast->m_transformed)[q * 4 + k].m_uv.m_x = %s.m_uv.m_x;
            ((SVertexT *)cast->m_transformed)[q * 4 + k].m_uv.m_y = %s.m_uv.m_y;
""" % ((e,) * 5)
TOPVT = ("    SVertexT *vt;\n    SFontList *fonts", "    SFontList *fonts")
REPL = {
    "base": [],
    "novt": [TOPVT, (OLD, body("v[q * 4 + k]"))],
    "novt_kq": [TOPVT, (OLD, body("v[k + q * 4]"))],
    "novt_keep": [(OLD, body("v[q * 4 + k]"))],
}
