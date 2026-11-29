"""Wave 42: EffBelt::Impl::Draw - the vertex setters as RenderWare-style macros."""
SCORE = ["Draw__Q34Test7EffBelt4ImplFv"]
SETRGBA = """inline void RwIm3DVertexSetRGBA(RwIm3DVertex *vert, u8 r, u8 g, u8 b, u8 a) {
    vert->color[0] = r;
    vert->color[1] = g;
    vert->color[2] = b;
    vert->color[3] = a;
}
"""
MRGBA = """#define RwIm3DVertexSetRGBA(vert, r, g, b, a) \
    do {                                      \
        (vert)->color[0] = (u8)(r);           \
        (vert)->color[1] = (u8)(g);           \
        (vert)->color[2] = (u8)(b);           \
        (vert)->color[3] = (u8)(a);           \
    } while (0)
"""
MRGBA2 = """#define RwIm3DVertexSetRGBA(vert, r, g, b, a) \
    {                                         \
        (vert)->color[0] = (r);               \
        (vert)->color[1] = (g);               \
        (vert)->color[2] = (b);               \
        (vert)->color[3] = (a);               \
    }
"""
SETPOS = """inline void RwIm3DVertexSetPos(RwIm3DVertex *vert, float x, float y, float z) {
    vert->objVertex.x = x;
    vert->objVertex.y = y;
    vert->objVertex.z = z;
}
"""
MPOS = """#define RwIm3DVertexSetPos(vert, px, py, pz) \
    {                                     \
        (vert)->objVertex.x = (px);       \
        (vert)->objVertex.y = (py);       \
        (vert)->objVertex.z = (pz);       \
    }
"""
P1 = """                float x = newest->m_position.x + side.x;
                float y = newest->m_position.y + side.y;
                float z = newest->m_position.z + side.z;
                vertex->objVertex.x = x;
                vertex->objVertex.y = y;
                vertex->objVertex.z = z;
"""
P2 = P1.replace("newest->", "point->")
Q1 = "                RwIm3DVertexSetPos(vertex, newest->m_position.x + side.x, newest->m_position.y + side.y,\n                                   newest->m_position.z + side.z);\n"
Q2 = Q1.replace("newest->", "point->")
P1L = """                float x = newest->m_position.x + side.x;
                float y = newest->m_position.y + side.y;
                float z = newest->m_position.z + side.z;
                RwIm3DVertexSetPos(vertex, x, y, z);
"""
REPL = {
  "inl_pos_loc": [(P1, P1L), (P2, P1L.replace("newest->", "point->"))],
  "m_pos_loc": [(SETPOS, MPOS), (P1, P1L), (P2, P1L.replace("newest->", "point->"))],
  "m_rgba": [(SETRGBA, MRGBA)],
  "m_rgba2": [(SETRGBA, MRGBA2)],
  "m_rgba_pos": [(SETRGBA, MRGBA), (SETPOS, MPOS), (P1, Q1), (P2, Q2)],
  "m_rgba2_pos": [(SETRGBA, MRGBA2), (SETPOS, MPOS), (P1, Q1), (P2, Q2)],
  "inl_pos": [(P1, Q1), (P2, Q2)],
  "m_pos": [(SETPOS, MPOS), (P1, Q1), (P2, Q2)],
}
