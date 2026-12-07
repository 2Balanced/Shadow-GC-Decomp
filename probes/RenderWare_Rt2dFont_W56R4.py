"""Wave 56 (R4): fn_80471300 (2 rows: the globals' lis takes r3, retail r4). Pass 0 of block 1
puts the parameter copy first (urgent: the count load and compare are the critical path, 6);
retail's lis must be scheduled ahead of it (r3 still live), i.e. the lis chain must be the
critical path: copies of the globals' address kept by opt_propagation off lengthen it and are
coalesced away after allocation."""
SCORE = ["fn_80471300", "fn_804737E4"]
import re as _re
_s = open("src/RenderWare/Rt2dFont.c", "rb").read().decode()
_s = _s.replace("\r\n", "\n")
OLD = _re.search(r"Rt2dFont \*fn_80471300\(Rt2dFont \*font\) \{\n.*?\n}\n", _s, _re.S).group(0)
REPL = {"cur": []}
PP0, PP1 = "#pragma opt_propagation off\n", "#pragma opt_propagation reset\n"
G0 = "    globals = &lbl_805E1950;\n"
C0 = "    codes = globals->glyphCodes;\n"
# The fn_80471300 variants below were run against the source before ng3 was applied (wave 56).
if G0 in OLD and C0 in OLD:
    D0 = "    Rt2dGlobals *globals;\n"
    def v(pre, post, *pairs):
        fn = OLD
        for a, b in pairs:
            assert a in fn, a
            fn = fn.replace(a, b, 1)
        return [(OLD, pre + fn + post)]
    REPL["pp"] = v(PP0, PP1)
    REPL["c1"] = v(PP0, PP1, (D0, D0 + "    Rt2dGlobals *g1;\n"), (C0, "    g1 = globals;\n    codes = g1->glyphCodes;\n"))
    REPL["c2"] = v(PP0, PP1, (D0, D0 + "    Rt2dGlobals *g1;\n    Rt2dGlobals *g2;\n"), (C0, "    g1 = globals;\n    g2 = g1;\n    codes = g2->glyphCodes;\n"))
    REPL["c2b"] = v(PP0, PP1, (D0, "    Rt2dGlobals *g2;\n    Rt2dGlobals *g1;\n" + D0), (C0, "    g1 = globals;\n    g2 = g1;\n    codes = g2->glyphCodes;\n"))
    REPL["c3"] = v(PP0, PP1, (D0, D0 + "    Rt2dGlobals *g1;\n    Rt2dGlobals *g2;\n    Rt2dGlobals *g3;\n"), (C0, "    g1 = globals;\n    g2 = g1;\n    g3 = g2;\n    codes = g3->glyphCodes;\n"))
    REPL["k1"] = v(PP0, PP1, (D0, D0 + "    s32 **pc;\n"), (C0, "    pc = &globals->glyphCodes;\n    codes = *pc;\n"))
    REPL["k1np"] = v("", "", (D0, D0 + "    s32 **pc;\n"), (C0, "    pc = &globals->glyphCodes;\n    codes = *pc;\n"))

    # Inline helpers: result and parameter copies are pass-0 MRs coalesced after allocation.
    INL = """static inline Rt2dGlobals *FontGlobalsW56(void) {
        return &lbl_805E1950;
    }

    static inline Rt2dGlobals *FontGlobals2W56(void) {
        return FontGlobalsW56();
    }

    static inline s32 *FontCodesW56(Rt2dGlobals *g) {
        return g->glyphCodes;
    }

    static inline s32 *FontCodes2W56(Rt2dGlobals *g) {
        Rt2dGlobals *h = g;

        return h->glyphCodes;
    }

    """
    def vi(*pairs):
        fn = OLD
        for a, b in pairs:
            assert a in fn, a
            fn = fn.replace(a, b, 1)
        return [(OLD, INL + fn)]
    REPL["i_g"] = vi((G0, "    globals = FontGlobalsW56();\n"))
    REPL["i_g2"] = vi((G0, "    globals = FontGlobals2W56();\n"))
    REPL["i_c"] = vi((C0, "    codes = FontCodesW56(globals);\n"))
    REPL["i_c2"] = vi((C0, "    codes = FontCodes2W56(globals);\n"))
    REPL["i_gc"] = vi((G0, "    globals = FontGlobalsW56();\n"), (C0, "    codes = FontCodesW56(globals);\n"))
    REPL["i_g2c"] = vi((G0, "    globals = FontGlobals2W56();\n"), (C0, "    codes = FontCodesW56(globals);\n"))
    REPL["i_g2c2"] = vi((G0, "    globals = FontGlobals2W56();\n"), (C0, "    codes = FontCodes2W56(globals);\n"))
    REPL["i_cg"] = vi((C0, "    codes = FontCodesW56(FontGlobalsW56());\n"))
    REPL["i_cg2"] = vi((C0, "    codes = FontCodes2W56(FontGlobals2W56());\n"))

    # opt_propagation off with the first loop walking the code list itself.
    L1 = "    for (i = 0; i < font->glyphCount; i++) {\n        s32 code = codes[i];\n"
    assert L1 in OLD
    REPL["pw"] = v(PP0, PP1, (L1, "    for (i = 0; i < font->glyphCount; i++) {\n        s32 code = *codes++;\n"))
    REPL["pw2"] = v(PP0, PP1, (L1, "    for (i = 0; i < font->glyphCount; i++, codes++) {\n        s32 code = *codes;\n"))
    REPL["pw3"] = v(PP0, PP1, (L1, "    for (i = font->glyphCount; i > 0; i--) {\n        s32 code = *codes++;\n"))
    REPL["pw4"] = v(PP0, PP1, (L1, "    for (i = 0; i < font->glyphCount; i++) {\n        s32 code = codes[0];\n        codes++;\n"))
    REPL["pw_np"] = v("", "", (L1, "    for (i = 0; i < font->glyphCount; i++) {\n        s32 code = *codes++;\n"))

    # The globals' base as the compiler's own pooled base (no globals variable).
    REPL["ng"] = v("", "", (D0, ""), (G0, ""), (C0, "    codes = lbl_805E1950.glyphCodes;\n"),
                   ("s32 code = globals->glyphCodes[i];", "s32 code = lbl_805E1950.glyphCodes[i];"))
    REPL["ng2"] = v("", "", (D0, ""), (G0, ""), (C0, ""), ("        s32 code = codes[i];\n", "        s32 code = lbl_805E1950.glyphCodes[i];\n"),
                   ("s32 code = globals->glyphCodes[i];", "s32 code = lbl_805E1950.glyphCodes[i];"))
    REPL["ng3"] = v("", "", (D0, ""), (G0, ""), (C0, ""), ("    s32 *codes;\n", ""), ("        s32 code = codes[i];\n", "        s32 code = lbl_805E1950.glyphCodes[i];\n"),
                   ("s32 code = globals->glyphCodes[i];", "s32 code = lbl_805E1950.glyphCodes[i];"))

# fn_804737E4: colsim wants the path cursor p numbered below c/file/i AND one more neighbour.
_f = _re.search(r"static inline void \*FontFindMetrics\(const RwChar \*name, RwChar \*path\) \{\n.*?\n}\n", _s, _re.S).group(0)
FD = "    s32 c;\n    void *file;\n    s32 i;\n    const RwChar *p;\n"
# Run against the source before fm_op1 was applied (wave 56).
if FD in _f:
    def ff(*pairs, extra=""):
        fn = _f
        for a, b in pairs:
            assert a in fn, a
            fn = fn.replace(a, b, 1)
        return [(_f, extra + fn)]
    PF = "    const RwChar *p;\n    s32 c;\n    void *file;\n    s32 i;\n"
    REPL["fm_p1"] = ff((FD, PF))
    REPL["fm_p2"] = ff((FD, "    s32 c;\n    const RwChar *p;\n    void *file;\n    s32 i;\n"))
    REPL["fm_p3"] = ff((FD, "    const RwChar *p;\n    void *file;\n    s32 i;\n    s32 c;\n"))
    REPL["fm_p4"] = ff((FD, "    const RwChar *p;\n    s32 i;\n    void *file;\n    s32 c;\n"))
    REPL["fm_src"] = [(_f, _f.replace("static inline void *FontFindMetrics(const RwChar *name, RwChar *path) {", "static inline void *FontFindMetrics(const RwChar *name, RwChar *path, const RwChar *src) {")
                           .replace(FD, PF).replace("    p = lbl_805E1950.fontPath;\n", "    p = src;\n")),
                      ("        file = FontFindMetrics(name, path);\n", "        file = FontFindMetrics(name, path, lbl_805E1950.fontPath);\n")]
    REPL["fm_dst"] = ff((FD, PF + "    RwChar *dst;\n"), ("    i = 0;\n", "    dst = path;\n    i = 0;\n"), ("            path[i] = 0;\n", "            dst[i] = 0;\n"), ("            path[i] = c;\n", "            dst[i] = c;\n"))
    REPL["fm_nm"] = ff((FD, PF + "    const RwChar *n;\n"), ("    i = 0;\n", "    n = name;\n    i = 0;\n"), ("rwstrcat(path, name);", "rwstrcat(path, n);"))
    REPL["fm_pc"] = ff((FD, PF + "    const RwChar *q;\n"), ("    p = lbl_805E1950.fontPath;\n", "    q = lbl_805E1950.fontPath;\n    p = q;\n"))
    # A written inline parameter is kept as a node of its own (coalesced away when its source dies).
    WN = "    i = 0;\n    file = 0;\n"
    REPL["fm_wn"] = ff((FD, PF), (WN, "    name = (const RwChar *)name;\n" + WN))
    REPL["fm_wn0"] = ff((WN, "    name = (const RwChar *)name;\n" + WN))
    REPL["fm_wp"] = ff((FD, PF), (WN, "    path = (RwChar *)path;\n" + WN))
    REPL["fm_wnp"] = ff((FD, PF), (WN, "    name = (const RwChar *)name;\n    path = (RwChar *)path;\n" + WN))
    REPL["fm_wn3"] = ff((FD, "    const RwChar *p;\n    void *file;\n    s32 i;\n    s32 c;\n"), (WN, "    name = (const RwChar *)name;\n" + WN))
    # The open call's result through an inline: its copies are coalesced nodes live in p's loop.
    OP = "            file = fn_8047A178(path, \"r\");\n"
    OPI1 = "static inline void *FontOpenW56(const RwChar *path) {\n    return fn_8047A178(path, \"r\");\n}\n\n"
    OPI2 = "static inline void *FontOpenW56(const RwChar *path) {\n    void *f;\n\n    f = fn_8047A178(path, \"r\");\n    return f;\n}\n\n"
    REPL["fm_op1"] = ff((FD, PF), (OP, "            file = FontOpenW56(path);\n"), extra=OPI1)
    REPL["fm_op2"] = ff((FD, PF), (OP, "            file = FontOpenW56(path);\n"), extra=OPI2)
    REPL["fm_op1b"] = ff((OP, "            file = FontOpenW56(path);\n"), extra=OPI1)
    REPL["fm_op2b"] = ff((OP, "            file = FontOpenW56(path);\n"), extra=OPI2)

# fn_80470C54: vertex 1's shading factor numbered above its colour products (colsim: v54 -> 69.5).
_g = _re.search(r"Rt2dFont \*fn_80470C54\(Rt2dFont \*font, const RwChar \*string, f32 height, RwV2d \*anchor,\n *Rt2dBrush \*brush\) \{\n.*?\n}\n", _s, _re.S).group(0)
V1 = """                if (brush->flags & 1) {
                    t = pos * recip;
                    FONTSHADE(vert[1].color, brush->v[0].color, brush->v[1].color, t);
"""
V0 = """                if (brush->flags & 1) {
                    t = pos * recip;
                    FONTSHADE(vert[0].color, brush->v[2].color, brush->v[3].color, t);
"""
V2 = """                if (brush->flags & 1) {
                    t = (pos + g->width) * recip;
                    FONTSHADE(vert[2].color, brush->v[2].color, brush->v[3].color, t);
"""
V3 = """                if (brush->flags & 1) {
                    t = (pos + g->width) * recip;
                    FONTSHADE(vert[3].color, brush->v[0].color, brush->v[1].color, t);
"""
assert V0 in _g and V1 in _g and V2 in _g and V3 in _g, "vertex blocks"
SCORE.append("fn_80470C54")
def gv(*pairs):
    fn = _g
    for a, b in pairs:
        assert a in fn, a
        fn = fn.replace(a, b, 1)
    return [(_g, fn)]
def ex(V, expr):
    return V.replace("                    t = %s;\n" % expr, "").replace(", t);", ", %s);" % expr)
REPL["sh_e1"] = gv((V1, ex(V1, "pos * recip")))
REPL["sh_e1b"] = gv((V1, ex(V1, "(pos * recip)")))
REPL["sh_e12"] = gv((V1, ex(V1, "pos * recip")), (V2, ex(V2, "(pos + g->width) * recip")))
REPL["sh_e13"] = gv((V1, ex(V1, "pos * recip")), (V3, ex(V3, "(pos + g->width) * recip")))
REPL["sh_e123"] = gv((V1, ex(V1, "pos * recip")), (V2, ex(V2, "(pos + g->width) * recip")), (V3, ex(V3, "(pos + g->width) * recip")))
REPL["sh_e0123"] = gv((V0, ex(V0, "pos * recip")), (V1, ex(V1, "pos * recip")), (V2, ex(V2, "(pos + g->width) * recip")), (V3, ex(V3, "(pos + g->width) * recip")))
# The shading as an inline function (its factor a parameter of the expansion).
SHI = """static inline void FontShadeW56(RwRGBA *out, const RwRGBAReal *base, const RwRGBAReal *d, f32 t) {
    RwRGBAReal col;

    col.red = d->red * t;
    col.green = d->green * t;
    col.blue = d->blue * t;
    col.alpha = d->alpha * t;
    col.red = base->red + col.red;
    col.green = base->green + col.green;
    col.blue = base->blue + col.blue;
    col.alpha = base->alpha + col.alpha;
    out->red = (u8)(RwInt32)col.red;
    out->green = (u8)(RwInt32)col.green;
    out->blue = (u8)(RwInt32)col.blue;
    out->alpha = (u8)(RwInt32)col.alpha;
}

"""
SHT = SHI.replace("FontShadeW56", "FontShadeTW56").replace("(RwRGBA *out, const RwRGBAReal *base, const RwRGBAReal *d, f32 t)", "(f32 t, RwRGBA *out, const RwRGBAReal *base, const RwRGBAReal *d)")
def inl(V, n, expr, name="FontShadeW56"):
    out = V.replace("FONTSHADE(vert[%d].color, " % n, name + "(&vert[%d].color, &" % n)
    out = out.replace(".color, brush->v[", ".color, &brush->v[", 1) if False else out
    import re
    m = re.search(r"%s\(&vert\[(\d)\]\.color, &brush->v\[(\d)\]\.color, brush->v\[(\d)\]\.color, t\);" % name, out)
    out = out.replace(m.group(0), "%s(&vert[%s].color, &brush->v[%s].color, &brush->v[%s].color, t);" % (name, m.group(1), m.group(2), m.group(3)))
    if expr:
        out = out.replace("                    t = %s;\n" % expr, "").replace(", t);", ", %s);" % expr)
    return out
def inlT(V, n, expr):
    out = inl(V, n, expr, "FontShadeTW56")
    import re
    m = re.search(r"FontShadeTW56\((&vert\[\d\]\.color, &brush->v\[\d\]\.color, &brush->v\[\d\]\.color), ([^;]*)\);", out)
    return out.replace(m.group(0), "FontShadeTW56(%s, %s);" % (m.group(2), m.group(1)))
def gvx(extra, *pairs):
    fn = _g
    for a, b in pairs:
        assert a in fn, a
        fn = fn.replace(a, b, 1)
    return [(_g, extra + fn)]
REPL["si_1"] = gvx(SHI, (V1, inl(V1, 1, None)))
REPL["si_1e"] = gvx(SHI, (V1, inl(V1, 1, "pos * recip")))
REPL["si_all"] = gvx(SHI, (V0, inl(V0, 0, None)), (V1, inl(V1, 1, None)), (V2, inl(V2, 2, None)), (V3, inl(V3, 3, None)))
REPL["si_alle"] = gvx(SHI, (V0, inl(V0, 0, "pos * recip")), (V1, inl(V1, 1, "pos * recip")), (V2, inl(V2, 2, "(pos + g->width) * recip")), (V3, inl(V3, 3, "(pos + g->width) * recip")))
REPL["st_1"] = gvx(SHT, (V1, inlT(V1, 1, None)))
REPL["st_all"] = gvx(SHT, (V0, inlT(V0, 0, None)), (V1, inlT(V1, 1, None)), (V2, inlT(V2, 2, None)), (V3, inlT(V3, 3, None)))
REPL["st_alle"] = gvx(SHT, (V0, inlT(V0, 0, "pos * recip")), (V1, inlT(V1, 1, "pos * recip")), (V2, inlT(V2, 2, "(pos + g->width) * recip")), (V3, inlT(V3, 3, "(pos + g->width) * recip")))
# Vertex 1's factor as an argument of the shape that numbered vertices 2/3's late (si_alle).
def alle(v1expr):
    return gvx(SHI, (V0, inl(V0, 0, "pos * recip")), (V1, inl(V1, 1, "pos * recip").replace(", pos * recip);", ", %s);" % v1expr)),
               (V2, inl(V2, 2, "(pos + g->width) * recip")), (V3, inl(V3, 3, "(pos + g->width) * recip")))
REPL["sa_z"] = alle("(pos + 0.0f) * recip")
REPL["sa_one"] = alle("pos * recip * 1.0f")
REPL["sa_rp"] = alle("recip * pos")
REPL["sa_par"] = alle("(pos) * (recip)")
REPL["sa_neg"] = alle("-(-pos * recip)")
# A second inline whose factor parameter is written (kept as a variable of the expansion).
SHW = SHI.replace("FontShadeW56", "FontShadeWW56").replace("    RwRGBAReal col;\n\n", "    RwRGBAReal col;\n\n    t = t;\n")
SHW2 = SHI.replace("FontShadeW56", "FontShadeWW56").replace("    RwRGBAReal col;\n\n", "    RwRGBAReal col;\n    f32 f = t;\n\n").replace(" * t;", " * f;")
def mix(extra, v0m, v1name, v1expr, v23="FontShadeW56"):
    v0 = V0 if v0m else inl(V0, 0, "pos * recip")
    v1 = inl(V1, 1, v1expr, v1name)
    v2 = inl(V2, 2, "(pos + g->width) * recip", v23)
    v3 = inl(V3, 3, "(pos + g->width) * recip", v23)
    return gvx(extra, (V0, v0), (V1, v1), (V2, v2), (V3, v3))
REPL["mw_a"] = mix(SHI + SHW, False, "FontShadeWW56", "pos * recip")
REPL["mw_b"] = mix(SHI + SHW, True, "FontShadeWW56", "pos * recip")
REPL["mw_c"] = mix(SHI + SHW, False, "FontShadeWW56", None)
REPL["mw_d"] = mix(SHI + SHW2, False, "FontShadeWW56", "pos * recip")
REPL["mw_e"] = mix(SHI + SHW, False, "FontShadeWW56", "pos * recip", "FontShadeWW56")
REPL["mw_all"] = gvx(SHW.replace("FontShadeWW56", "FontShadeW56"), (V0, inl(V0, 0, "pos * recip")), (V1, inl(V1, 1, "pos * recip")), (V2, inl(V2, 2, "(pos + g->width) * recip")), (V3, inl(V3, 3, "(pos + g->width) * recip")))
REPL["mw_allv"] = gvx(SHW.replace("FontShadeWW56", "FontShadeW56"), (V0, inl(V0, 0, None)), (V1, inl(V1, 1, None)), (V2, inl(V2, 2, None)), (V3, inl(V3, 3, None)))
# The written-factor inline (vertices 1-3) with the blue sum numbered apart (colsim: above the alpha product).
def shw(body_old, body_new, decl=""):
    s2 = SHW.replace(body_old, body_new)
    if decl:
        s2 = s2.replace("    RwRGBAReal col;\n", decl)
    assert s2 != SHW
    return s2
BS0 = "    col.blue = base->blue + col.blue;\n"
BO0 = "    out->blue = (u8)(RwInt32)col.blue;\n"
SB_a = shw(BS0, "").replace(BO0, "    out->blue = (u8)(RwInt32)(base->blue + col.blue);\n")
SB_b = shw(BS0, "    blue = base->blue + col.blue;\n", "    f32 blue;\n    RwRGBAReal col;\n").replace(BO0, "    out->blue = (u8)(RwInt32)blue;\n")
SB_c = shw(BS0, "    blue = base->blue + col.blue;\n", "    RwRGBAReal col;\n    f32 blue;\n").replace(BO0, "    out->blue = (u8)(RwInt32)blue;\n")
SUM = SHW.replace("    RwRGBAReal col;\n", "    RwRGBAReal col;\n    RwRGBAReal sum;\n")
for ch in ("red", "green", "blue", "alpha"):
    SUM = SUM.replace("    col.%s = base->%s + col.%s;\n" % (ch, ch, ch), "    sum.%s = base->%s + col.%s;\n" % (ch, ch, ch)).replace("(RwInt32)col.%s;" % ch, "(RwInt32)sum.%s;" % ch)
SUM2 = SUM.replace("    RwRGBAReal col;\n    RwRGBAReal sum;\n", "    RwRGBAReal sum;\n    RwRGBAReal col;\n")
for nm, body in (("sb_a", SB_a), ("sb_b", SB_b), ("sb_c", SB_c), ("sb_sum", SUM), ("sb_sum2", SUM2)):
    REPL[nm] = mix(SHI + body, False, "FontShadeWW56", "pos * recip", "FontShadeWW56")
# Vertices 2/3: retail computes the alpha product second; product orders for their inline.
PR = ["    col.red = d->red * t;\n", "    col.green = d->green * t;\n", "    col.blue = d->blue * t;\n", "    col.alpha = d->alpha * t;\n"]
assert "".join(PR) in SHW
for nm, order in (("po_ragb", (0, 3, 1, 2)), ("po_arg", (3, 0, 1, 2)), ("po_rgab", (0, 1, 3, 2)), ("po_gbra", (1, 2, 0, 3))):
    S23 = SHW.replace("FontShadeWW56", "FontShadeRW56").replace("".join(PR), "".join(PR[k] for k in order))
    REPL[nm] = mix(SHI + SHW + S23, False, "FontShadeWW56", "pos * recip", "FontShadeRW56")
