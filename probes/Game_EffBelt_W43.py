"""Wave 43: EffBelt::Impl::Draw - retail loads green before blue and y before z (GC/2.7: blue
before green, z before y). The const lever: the points and the colour read through pointers to
const, and the position added through an inline function over const references."""
SCORE = ["Draw__Q34Test7EffBelt4ImplFv"]
NEW = "    BeltPoint *newest = m_ring.Get(0);\n    BeltPoint *point;\n"
C1 = "                RwIm3DVertexSetRGBA(vertex, m_color.m_r, m_color.m_g, m_color.m_b,\n                                    (int)newest->m_alpha);\n"
C2 = "                RwIm3DVertexSetRGBA(vertex, m_color.m_r, m_color.m_g, m_color.m_b,\n                                    (int)point->m_alpha);\n"
H = "void EffBelt::Impl::Draw() {\n"


def P(who):
    return ("                float x = %s->m_position.x + side.x;\n                float y = %s->m_position.y + side.y;\n"
            "                float z = %s->m_position.z + side.z;\n                vertex->objVertex.x = x;\n"
            "                vertex->objVertex.y = y;\n                vertex->objVertex.z = z;\n" % (who, who, who))


ADD = ("static inline void AddV3d(RwV3d *out, const Vec3f &a, const Vec3f &b) {\n"
       "    out->x = a.x + b.x;\n    out->y = a.y + b.y;\n    out->z = a.z + b.z;\n}\n\n")
REPL = {
    "const_points": [(NEW, "    const BeltPoint *newest = m_ring.Get(0);\n    const BeltPoint *point;\n")],
    "const_color": [(C1, C1.replace("m_color.m_", "color->m_")), (C2, C2.replace("m_color.m_", "color->m_")),
                    (NEW, NEW + "    const UnkColor_8040D2EC *color = &m_color;\n")],
    "const_both": [(NEW, "    const BeltPoint *newest = m_ring.Get(0);\n    const BeltPoint *point;\n    const UnkColor_8040D2EC *color = &m_color;\n"),
                   (C1, C1.replace("m_color.m_", "color->m_")), (C2, C2.replace("m_color.m_", "color->m_"))],
    "add_inline": [(H, ADD + H), (P("newest"), "                AddV3d(&vertex->objVertex, newest->m_position, side);\n"),
                   (P("point"), "                AddV3d(&vertex->objVertex, point->m_position, side);\n")],
    "add_inline_const": [(H, ADD + H), (NEW, "    const BeltPoint *newest = m_ring.Get(0);\n    const BeltPoint *point;\n"),
                         (P("newest"), "                AddV3d(&vertex->objVertex, newest->m_position, side);\n"),
                         (P("point"), "                AddV3d(&vertex->objVertex, point->m_position, side);\n")],
}
