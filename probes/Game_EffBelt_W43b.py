"""Wave 43, round 2: EffBelt::Impl::Draw - in the second loop retail keeps the red in r6 (GC/2.7:
r0), as if the alpha's conversion were live across the red's store; the alpha converted into a
local first, in one loop or both, and the vertex pointer formed after the colour."""
SCORE = ["Draw__Q34Test7EffBelt4ImplFv"]
C1 = "                RwIm3DVertexSetRGBA(vertex, m_color.m_r, m_color.m_g, m_color.m_b,\n                                    (int)newest->m_alpha);\n"
C2 = "                RwIm3DVertexSetRGBA(vertex, m_color.m_r, m_color.m_g, m_color.m_b,\n                                    (int)point->m_alpha);\n"


def A(who, t):
    return ("                %s alpha = (int)%s->m_alpha;\n" % (t, who) +
            "                RwIm3DVertexSetRGBA(vertex, m_color.m_r, m_color.m_g, m_color.m_b, alpha);\n")


REPL = {}
for t in ("u8", "int", "u32"):
    REPL["a2_" + t] = [(C2, A("point", t))]
    REPL["a12_" + t] = [(C1, A("newest", t)), (C2, A("point", t))]
V2 = "                RwIm3DVertex *vertex = &vertices[parity + i * 2];\n"
REPL["v2_after_alpha"] = [(V2 + C2, "                u8 alpha = (int)point->m_alpha;\n" + V2 +
                           "                RwIm3DVertexSetRGBA(vertex, m_color.m_r, m_color.m_g, m_color.m_b, alpha);\n")]
REPL["v2_index_local"] = [(V2, "                int at = parity + i * 2;\n                RwIm3DVertex *vertex = &vertices[at];\n")]
REPL["v2_ptr_arith"] = [(V2, "                RwIm3DVertex *vertex = vertices + (parity + i * 2);\n")]
