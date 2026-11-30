"""Wave 44: InitTextCast, the branch locals declared once (at the function top, C89 style) instead
of in each branch."""
SCORE = ["InitTextCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv"]
TOP = "    SVertexT *vt;\n"
X0 = ("            float x0 = info->m_corners[0].m_x + x;\n", "            x0 = info->m_corners[0].m_x + x;\n")
SC1 = ("            float scale = h / height;\n", "            scale = h / height;\n")
SC2 = ("            float scale = size->m_y * (pat->m_uv[1].m_y - pat->m_uv[0].m_y) / height;\n", "            scale = size->m_y * (pat->m_uv[1].m_y - pat->m_uv[0].m_y) / height;\n")
Q = ("            SVertexT *q = &v[nv];\n", "            q = &v[nv];\n")
def top(decls, *r):
    return [(TOP, TOP + "".join("    %s;\n" % d for d in decls))] + list(r)
REPL = {
    "base": [],
    "x0": top(["float x0"], X0),
    "sc": top(["float scale"], SC1, SC2),
    "x0_sc": top(["float x0", "float scale"], X0, SC1, SC2),
    "sc_x0": top(["float scale", "float x0"], X0, SC1, SC2),
    "q": top(["SVertexT *q"], Q),
    "q_x0_sc": top(["SVertexT *q", "float x0", "float scale"], Q, X0, SC1, SC2),
    "x0_sc_q": top(["float x0", "float scale", "SVertexT *q"], Q, X0, SC1, SC2),
}
TOP2 = "    SVertexT *vt;\n"
