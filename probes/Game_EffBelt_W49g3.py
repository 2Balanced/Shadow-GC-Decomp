"""Wave 49 (g3): Draw with the float alpha (t1's lever). Setter parameter orders."""
SCORE = ["Draw__Q34Test7EffBelt4ImplFv"]
NL = chr(10)
H = "inline void RwIm3DVertexSetRGBA(RwIm3DVertex *vert, u8 r, u8 g, u8 b, u8 a) {"
C1 = "RwIm3DVertexSetRGBA(vertex, m_color.m_r, m_color.m_g, m_color.m_b,"
REPL = {
    "base": [],
    "rbg": [(H, "inline void RwIm3DVertexSetRGBA(RwIm3DVertex *vert, u8 r, u8 b, u8 g, u8 a) {"),
            (C1, "RwIm3DVertexSetRGBA(vertex, m_color.m_r, m_color.m_b, m_color.m_g,")],
}
C1a = "                RwIm3DVertexSetRGBA(vertex, m_color.m_r, m_color.m_g, m_color.m_b," + NL + "                                    newest->m_alpha);"
C2a = "                RwIm3DVertexSetRGBA(vertex, m_color.m_r, m_color.m_g, m_color.m_b," + NL + "                                    point->m_alpha);"
def loc(t, call):
    return [(C1a, t + call.replace("ALPHA", "newest->m_alpha")), (C2a, t + call.replace("ALPHA", "point->m_alpha"))]
I = "                "
REPL.update({
    "gloc": loc(I + "u8 g = m_color.m_g;" + NL, I + "RwIm3DVertexSetRGBA(vertex, m_color.m_r, g, m_color.m_b, ALPHA);"),
    "gloc_int": loc(I + "int g = m_color.m_g;" + NL, I + "RwIm3DVertexSetRGBA(vertex, m_color.m_r, g, m_color.m_b, ALPHA);"),
    "gloc_comma": loc("", I + "RwIm3DVertexSetRGBA(vertex, m_color.m_r, m_color.m_g, (0, m_color.m_b), ALPHA);"),
    "gloc_rbg": loc(I + "u8 g = m_color.m_g;" + NL + I + "u8 b = m_color.m_b;" + NL, I + "RwIm3DVertexSetRGBA(vertex, m_color.m_r, g, b, ALPHA);"),
    "gloc_bg": loc(I + "u8 g = m_color.m_g;" + NL + I + "u8 b = m_color.m_b;" + NL + I + "u8 r = m_color.m_r;" + NL, I + "RwIm3DVertexSetRGBA(vertex, r, g, b, ALPHA);"),
})
C2 = "RwIm3DVertexSetRGBA(vertex, m_color.m_r, m_color.m_g, m_color.m_b,"
for gt in ("int", "u32", "s32", "u16", "s8", "char", "s16"):
    for bt in ("u8", gt):
        REPL["rbg_g%s_b%s" % (gt, bt)] = [(H, "inline void RwIm3DVertexSetRGBA(RwIm3DVertex *vert, u8 r, %s b, %s g, u8 a) {" % (bt, gt)),
            (C2, "RwIm3DVertexSetRGBA(vertex, m_color.m_r, m_color.m_b, m_color.m_g,")]
    REPL["rgb_r%s" % gt] = [(H, "inline void RwIm3DVertexSetRGBA(RwIm3DVertex *vert, %s r, u8 g, u8 b, u8 a) {" % gt)]
BODY = "    vert->color[0] = r;" + NL + "    vert->color[1] = g;" + NL + "    vert->color[2] = b;" + NL + "    vert->color[3] = a;" + NL
def rbgbody(body):
    return [(H + NL + BODY, "inline void RwIm3DVertexSetRGBA(RwIm3DVertex *vert, u8 r, u8 b, u8 g, u8 a) {" + NL + body),
            (C2, "RwIm3DVertexSetRGBA(vertex, m_color.m_r, m_color.m_b, m_color.m_g,")]
REPL.update({
    "rbg_loc_gb": rbgbody("    u8 green = g;" + NL + "    u8 blue = b;" + NL + BODY.replace("= g;", "= green;").replace("= b;", "= blue;")),
    "rbg_loc_bg": rbgbody("    u8 blue = b;" + NL + "    u8 green = g;" + NL + BODY.replace("= g;", "= green;").replace("= b;", "= blue;")),
    "rbg_loc_g": rbgbody("    u8 green = g;" + NL + BODY.replace("= g;", "= green;")),
    "rbg_loc_b": rbgbody("    u8 blue = b;" + NL + BODY.replace("= b;", "= blue;")),
    "rbg_loc_rgb": rbgbody("    u8 c[3];" + NL + "    c[0] = r; c[1] = g; c[2] = b;" + NL + BODY.replace("= r;", "= c[0];").replace("= g;", "= c[1];").replace("= b;", "= c[2];")),
})
V2 = "                RwIm3DVertex *vertex = &vertices[parity + i * 2];" + NL + "                RwIm3DVertexSetRGBA(vertex, "
V1 = "                RwIm3DVertex *vertex = &vertices[i * 2];" + NL + "                RwIm3DVertexSetRGBA(vertex, "
REPL.update({
    "vin2": [(V2, "                RwIm3DVertex *vertex;" + NL + "                RwIm3DVertexSetRGBA(vertex = &vertices[parity + i * 2], ")],
    "vin12": [(V2, "                RwIm3DVertex *vertex;" + NL + "                RwIm3DVertexSetRGBA(vertex = &vertices[parity + i * 2], "),
              (V1, "                RwIm3DVertex *vertex;" + NL + "                RwIm3DVertexSetRGBA(vertex = &vertices[i * 2], ")],
})
HR = (H, "inline void RwIm3DVertexSetRGBA(RwIm3DVertex *vert, u8 r, u8 b, u8 g, u8 a) {")
REPL.update({
    "rbg2": [HR, (C1a, C1a.replace("m_color.m_g, m_color.m_b", "m_color.m_b, m_color.m_g")), (C2a, C2a.replace("m_color.m_g, m_color.m_b", "m_color.m_b, m_color.m_g"))],
    "rbg_only2": [HR, (C1a, C1a.replace("RwIm3DVertexSetRGBA", "RwIm3DVertexSetRGB_")), (C2a, C2a.replace("m_color.m_g, m_color.m_b", "m_color.m_b, m_color.m_g")),
                  (H, "inline void RwIm3DVertexSetRGB_(RwIm3DVertex *vert, u8 r, u8 g, u8 b, u8 a) {" + NL + BODY + "}" + NL + H)],
})
GG = "inline u8 GreenOf(const UnkColor_8040D2EC &c) {" + NL + "    return c.m_g;" + NL + "}" + NL
GP = "inline u8 GreenOfP(const UnkColor_8040D2EC *c) {" + NL + "    return c->m_g;" + NL + "}" + NL
def both(old, new):
    return [(C1a, C1a.replace(old, new)), (C2a, C2a.replace(old, new))]
REPL.update({
    "ggetter": [(H, GG + H)] + both("m_color.m_g,", "GreenOf(m_color),"),
    "ggetterp": [(H, GP + H)] + both("m_color.m_g,", "GreenOfP(&m_color),"),
    "ggetter_int": [(H, GG.replace("inline u8", "inline int") + H)] + both("m_color.m_g,", "GreenOf(m_color),"),
})
REPL.update({
    "gloc_get": [(H, GG + H)] + loc(I + "u8 g = GreenOf(m_color);" + NL, I + "RwIm3DVertexSetRGBA(vertex, m_color.m_r, g, m_color.m_b, ALPHA);"),
    "gloc_get_rbg": [HR, (H, GG + H)] + loc(I + "u8 g = GreenOf(m_color);" + NL, I + "RwIm3DVertexSetRGBA(vertex, m_color.m_r, m_color.m_b, g, ALPHA);"),
    "gloc_rbg": [HR] + loc(I + "u8 g = m_color.m_g;" + NL, I + "RwIm3DVertexSetRGBA(vertex, m_color.m_r, m_color.m_b, g, ALPHA);"),
})
G2 = "                RwIm3DVertex *vertex = &vertices[parity + i * 2];" + NL + "                u8 g = GreenOf(m_color);" + NL + "                RwIm3DVertexSetRGBA(vertex, "
def gl(extra):
    return [(H, GG + H)] + loc(I + "u8 g = GreenOf(m_color);" + NL, I + "RwIm3DVertexSetRGBA(vertex, m_color.m_r, g, m_color.m_b, ALPHA);") + extra
REPL.update({
    "gg_vin2": gl([(G2, "                RwIm3DVertex *vertex;" + NL + "                u8 g = GreenOf(m_color);" + NL + "                RwIm3DVertexSetRGBA(vertex = &vertices[parity + i * 2], ")]),
    "gg_vafter": gl([(G2, "                u8 g = GreenOf(m_color);" + NL + "                RwIm3DVertex *vertex = &vertices[parity + i * 2];" + NL + "                RwIm3DVertexSetRGBA(vertex, ")]),
    "gg_vptr": gl([(G2, "                RwIm3DVertex *vertex = vertices + parity + i * 2;" + NL + "                u8 g = GreenOf(m_color);" + NL + "                RwIm3DVertexSetRGBA(vertex, ")]),
    "gg_vptr2": gl([(G2, "                RwIm3DVertex *vertex = &vertices[i * 2 + parity];" + NL + "                u8 g = GreenOf(m_color);" + NL + "                RwIm3DVertexSetRGBA(vertex, ")]),
})
DR = "void EffBelt::Impl::Draw() {"
for pr in ("opt_common_subs off", "opt_strength_reduction off", "opt_loop_invariants off", "opt_propagation off", "opt_lifetimes off", "opt_dead_assignments off"):
    k = pr.split()[0]
    REPL["gg_" + k] = REPL["gloc_get"] + [(DR, "#pragma " + pr + NL + DR)]
    REPL["ggv_" + k] = REPL["gg_vin2"] + [(DR, "#pragma " + pr + NL + DR)]
P2 = ("                float z = point->m_position.z + side.z;" + NL + "                vertex->objVertex.x = x;" + NL +
      "                vertex->objVertex.y = y;" + NL + "                vertex->objVertex.z = z;" + NL + "                AssignVector(side, fn_8040B67C(&turn, &side));" + NL + "            }" + NL + "            if (fn_8049A82C")
def nv(vexpr, decl=""):
    return REPL["gloc_get"] + [
        (G2, decl + "                u8 g = GreenOf(m_color);" + NL + "                RwIm3DVertexSetRGBA(" + vexpr + ", "),
        (P2, P2.replace("vertex->", "(" + vexpr + ")->"))]
REPL.update({
    "nv_amp": nv("&vertices[parity + i * 2]"),
    "nv_plus": nv("vertices + (parity + i * 2)"),
    "nv_idx": nv("&vertices[k]", "                int k = parity + i * 2;" + NL),
})
