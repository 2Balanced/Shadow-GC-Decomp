"""Wave 42: EffBelt::Impl::Draw - order of the position statements and the colour setter's parameters."""
import itertools
SCORE = ["Draw__Q34Test7EffBelt4ImplFv"]
SETRGBA = """inline void RwIm3DVertexSetRGBA(RwIm3DVertex *vert, u8 r, u8 g, u8 b, u8 a) {
    vert->color[0] = r;
    vert->color[1] = g;
    vert->color[2] = b;
    vert->color[3] = a;
}
"""
BG = """inline void RwIm3DVertexSetRGBA(RwIm3DVertex *vert, u8 r, u8 b, u8 g, u8 a) {
    vert->color[0] = r;
    vert->color[1] = g;
    vert->color[2] = b;
    vert->color[3] = a;
}
"""
C1 = "RwIm3DVertexSetRGBA(vertex, m_color.m_r, m_color.m_g, m_color.m_b,"
C1BG = "RwIm3DVertexSetRGBA(vertex, m_color.m_r, m_color.m_b, m_color.m_g,"
def P(who, order):
    d = {"x": "                float x = %s->m_position.x + side.x;\n" % who,
         "y": "                float y = %s->m_position.y + side.y;\n" % who,
         "z": "                float z = %s->m_position.z + side.z;\n" % who}
    return "".join(d[k] for k in order) + "                vertex->objVertex.x = x;\n                vertex->objVertex.y = y;\n                vertex->objVertex.z = z;\n"
REPL = {}
for order in itertools.permutations("xyz"):
    o = "".join(order)
    if o == "xyz":
        pass
    base = [(P("newest", "xyz"), P("newest", o)), (P("point", "xyz"), P("point", o))]
    REPL["p_" + o] = base
    REPL["bg_" + o] = base + [(SETRGBA, BG), (C1, C1BG), (C1, C1BG)]
