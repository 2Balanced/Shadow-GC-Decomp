"""Wave 44: InitTextCast.  Retail keeps two induction temporaries of step 80 (the quad pointer and
the width read-back at the end of the textured branch), GC/2.7 merges them when both index v by
n * 4."""
SCORE = ["InitTextCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv"]
Q = "        SVertexT *q = &v[n * 4];\n"
QS = "struct SQuadT {\n    SVertexT m_v[4];\n};\n\n"
A = "/* Builds the quads of a text cast from its string and font. */\n"
REPL = {
    "base": [],
    "bytes": [(Q, "        SVertexT *q = (SVertexT *)((u8 *)v + n * 0x50);\n")],
    "quad": [(A, QS + A), (Q, "        SVertexT *q = ((SQuadT *)v)[n].m_v;\n")],
    "quad2": [(A, QS + A), (Q, "        SQuadT *quad = &((SQuadT *)v)[n];\n        SVertexT *q = quad->m_v;\n")],
    "castv": [(Q, "        SVertexT *q = &((SVertexT *)cast->m_vertices)[n * 4];\n")],
}

TL = "            x += spacing + (v[n * 4 + 2].m_pos.m_x - v[n * 4].m_pos.m_x);\n"
REPL.update({
    "idx_tail": [(TL, "            s32 first = n * 4;\n            x += spacing + (v[first + 2].m_pos.m_x - v[first].m_pos.m_x);\n")],
    "idx_top": [(Q, "        s32 first = n * 4;\n" + Q), (TL, "            x += spacing + (v[first + 2].m_pos.m_x - v[first].m_pos.m_x);\n")],
    "idx_top_q": [(Q, "        s32 first = n * 4;\n        SVertexT *q = &v[first];\n"), (TL, "            x += spacing + (v[n * 4 + 2].m_pos.m_x - v[n * 4].m_pos.m_x);\n")],
    "tail_u": [(TL, "            x += spacing + (v[(u32)n * 4 + 2].m_pos.m_x - v[(u32)n * 4].m_pos.m_x);\n")],
    "q_u": [(Q, "        SVertexT *q = &v[(u32)n * 4];\n")],
    "tail_castv": [(TL, "            x += spacing + (((SVertexT *)cast->m_vertices)[n * 4 + 2].m_pos.m_x - ((SVertexT *)cast->m_vertices)[n * 4].m_pos.m_x);\n")],
    "q_in_branches": [(Q, ""), ("        if (pattern < 0) {\n", "        if (pattern < 0) {\n            SVertexT *q = &v[n * 4];\n"), ("            SPattern *pat = &scene->m_patterns[pattern];\n", "            SVertexT *q = &v[n * 4];\n            SPattern *pat = &scene->m_patterns[pattern];\n")],
    "tail_q": [(TL, "            x += spacing + (q[2].m_pos.m_x - q[0].m_pos.m_x);\n")],
})

QB = REPL["q_in_branches"]
NE = "        }\n        n++;\n    }\n    cast->m_quadCount = n;\n"
NE2 = "        }\n    }\n    cast->m_quadCount = n;\n"
XW = "            x += w + spacing;\n"
REPL.update({
    "n_in_branches": QB + [(NE, NE2), (XW, XW + "            n++;\n"), (TL, TL + "            n++;\n")],
    "n_in_branches_qtop": [(NE, NE2), (XW, XW + "            n++;\n"), (TL, TL + "            n++;\n")],
    "n_before_tail": QB + [(NE, NE2), (XW, "            n++;\n" + XW), (TL, "            n++;\n            x += spacing + (v[(n - 1) * 4 + 2].m_pos.m_x - v[(n - 1) * 4].m_pos.m_x);\n")],
    "n_before_x": QB + [(NE, NE2), (XW, "            n++;\n" + XW), (TL, TL + "            n++;\n")],
})

NB = REPL["n_in_branches"]
N0 = "    s32 n = 0;\n    for (s32 i = 0; i < len; i++) {\n"
TLV = "            x += spacing + (v[nv + 2].m_pos.m_x - v[nv].m_pos.m_x);\n"
REPL.update({
    "nv_tail": QB + [(NE, NE2), (N0, "    s32 n = 0;\n    s32 nv = 0;\n    for (s32 i = 0; i < len; i++) {\n"), (XW, XW + "            n++;\n            nv += 4;\n"), (TL, TLV + "            n++;\n            nv += 4;\n")],
    "nv_tail_b": QB + [(NE, NE2), (N0, "    s32 nv = 0;\n    s32 n = 0;\n    for (s32 i = 0; i < len; i++) {\n"), (XW, XW + "            nv += 4;\n            n++;\n"), (TL, TLV + "            nv += 4;\n            n++;\n")],
    "nv_q": [(NE, NE2), (N0, "    s32 n = 0;\n    s32 nv = 0;\n    for (s32 i = 0; i < len; i++) {\n"), (XW, XW + "            n++;\n            nv += 4;\n"), (TL, TL + "            n++;\n            nv += 4;\n"),
             (Q, ""), ("        if (pattern < 0) {\n", "        if (pattern < 0) {\n            SVertexT *q = &v[nv];\n"), ("            SPattern *pat = &scene->m_patterns[pattern];\n", "            SVertexT *q = &v[nv];\n            SPattern *pat = &scene->m_patterns[pattern];\n")],
})
