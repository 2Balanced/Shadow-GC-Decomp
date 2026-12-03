"""Wave 50 (R2): fn_80470C54. schedtrace/alloctrace (now on GC/1.3.2): in the second vertex the
shading factor is a low-numbered web of `t` coloured after the four products (f7), where retail's
is coloured before them (f4), as a back-end temporary would be: the factor written as the
expression itself in some vertices instead of through `t`."""
import os
import itertools

SCORE = ["fn_80470C54"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dFont.c"),
            encoding="utf-8").read()
_a = _src.index("Rt2dFont *fn_80470C54(Rt2dFont *font, const RwChar *string, f32 height, RwV2d *anchor,\n                      Rt2dBrush *brush) {")
FN = _src[_a:_src.index("\n}\n", _a) + 3]

V = [
    ("                    t = pos * recip;\n                    FONTSHADE(vert[0].color, brush->v[2].color, brush->v[3].color, t);\n",
     "                    FONTSHADE(vert[0].color, brush->v[2].color, brush->v[3].color, pos * recip);\n"),
    ("                    t = pos * recip;\n                    FONTSHADE(vert[1].color, brush->v[0].color, brush->v[1].color, t);\n",
     "                    FONTSHADE(vert[1].color, brush->v[0].color, brush->v[1].color, pos * recip);\n"),
    ("                    t = (pos + g->width) * recip;\n                    FONTSHADE(vert[2].color, brush->v[2].color, brush->v[3].color, t);\n",
     "                    FONTSHADE(vert[2].color, brush->v[2].color, brush->v[3].color, (pos + g->width) * recip);\n"),
    ("                    t = (pos + g->width) * recip;\n                    FONTSHADE(vert[3].color, brush->v[0].color, brush->v[1].color, t);\n",
     "                    FONTSHADE(vert[3].color, brush->v[0].color, brush->v[1].color, (pos + g->width) * recip);\n"),
]
REPL = {}
for bits in itertools.product((0, 1), repeat=4):
    fn = FN
    for k, b in enumerate(bits):
        assert V[k][0] in fn, k
        if b:
            fn = fn.replace(V[k][0], V[k][1], 1)
    REPL["e" + "".join(map(str, bits))] = [(FN, fn)] if any(bits) else []

def w(*pairs):
    fn = FN
    for a, b in pairs:
        assert a in fn, a
        fn = fn.replace(a, b, 1)
    return [(FN, fn)]

T1 = V[1][0]
REPL.update({
    "blk1": w((T1, "                    {\n                        f32 t1 = pos * recip;\n                        FONTSHADE(vert[1].color, brush->v[0].color, brush->v[1].color, t1);\n                    }\n")),
    "blk_all": w(*[(V[k][0], "                    {\n                        f32 tk = %s;\n                        FONTSHADE(%s, tk);\n                    }\n" % (V[k][0].split("t = ")[1].split(";")[0], V[k][0].split("FONTSHADE(")[1].rsplit(", t);")[0])) for k in range(4)]),
    "t_noinit_top": w(("                f32 t;\n", "")),
})

M0 = _src[_src.index("#define FONTSHADE(out, base, d, t)"):_src.index("    } while (0)\n", _src.index("#define FONTSHADE")) + len("    } while (0)\n")]
def mac(decl_after):
    m = M0.replace("#define FONTSHADE(out, base, d, t)", "#define FONTSHADE(out, base, d, tv)")
    if decl_after:
        m = m.replace("        RwRGBAReal col;                            \\n",
                      "        RwRGBAReal col;                            \\n        RwReal t = (tv);                           \\n")
    else:
        m = m.replace("        RwRGBAReal col;                            \\n",
                      "        RwReal t = (tv);                           \\n        RwRGBAReal col;                            \\n")
    return m
for da in (0, 1):
    for keep in (0, 1):
        fn = FN
        if not keep:
            for k in range(4):
                fn = fn.replace(V[k][0], V[k][1], 1)
        REPL["mac_after%d_keep%d" % (da, keep)] = [(M0, mac(da)), (FN, fn)]

M_nocol = M0.replace("        RwRGBAReal col;                            \\n", "")
TD = "                f32 t;\n"
REPL.update({
    "col_after_t": [(M0, M_nocol), (FN, FN.replace(TD, TD + "                RwRGBAReal col;\n", 1))],
    "col_before_t": [(M0, M_nocol), (FN, FN.replace(TD, "                RwRGBAReal col;\n" + TD, 1))],
    "col_fn_top": [(M0, M_nocol), (FN, FN.replace("    f32 pos;\n", "    RwRGBAReal col;\n    f32 pos;\n", 1))],
    "col_fn_end": [(M0, M_nocol), (FN, FN.replace("    RwMatrix *ltm;\n", "    RwMatrix *ltm;\n    RwRGBAReal col;\n", 1))],
    "t_fn_top": [(FN, FN.replace(TD, "", 1).replace("    f32 pos;\n", "    f32 t;\n    f32 pos;\n", 1))],
    "t_fn_end": [(FN, FN.replace(TD, "", 1).replace("    RwMatrix *ltm;\n", "    RwMatrix *ltm;\n    f32 t;\n", 1))],
})
