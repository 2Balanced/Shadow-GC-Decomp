"""Wave 43, round 7 of fn_80470C54: the shading as an inline function (retail numbers the shading
factor f7 in the first vertex, f4 in the second and f7 in the last two, with other products)."""
import os

SCORE = ["fn_80470C54"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dFont.c"),
            encoding="utf-8").read()
_a = _src.index("static void FontCopyRGBA")
_c = _src.index("#define FONTSHADE")
SHADE = _src[_c:_a]

BODY_SCALE_ADD = ("    col.red = d->red * t;\n    col.green = d->green * t;\n    col.blue = d->blue * t;\n    col.alpha = d->alpha * t;\n"
                  "    col.red = base->red + col.red;\n    col.green = base->green + col.green;\n"
                  "    col.blue = base->blue + col.blue;\n    col.alpha = base->alpha + col.alpha;\n")
CONV = ("    out->red = (u8)(RwInt32)col.red;\n    out->green = (u8)(RwInt32)col.green;\n"
        "    out->blue = (u8)(RwInt32)col.blue;\n    out->alpha = (u8)(RwInt32)col.alpha;\n")


def fn(params, pre, body=BODY_SCALE_ADD, conv=CONV, decl="    RwRGBAReal col;\n"):
    return ("static void FontShade(%s) {\n%s%s\n%s%s}\n" % (params, decl, pre, body, conv))


SH_F = fn("RwRGBA *out, const RwRGBAReal *base, const RwRGBAReal *d, f32 t", "") + \
    "#define FONTSHADE(out, base, d, t) FontShade(&(out), &(base), &(d), (t))\n"
SH_F_NC = fn("RwRGBA *out, RwRGBAReal *base, RwRGBAReal *d, f32 t", "") + \
    "#define FONTSHADE(out, base, d, t) FontShade(&(out), &(base), &(d), (t))\n"
SH_F_PR = fn("RwRGBA *out, const RwRGBAReal *base, const RwRGBAReal *d, f32 pos, f32 recip",
             "", decl="    RwRGBAReal col;\n    f32 t = pos * recip;\n") + \
    "#define FONTSHADE(out, base, d, t) FontShade(&(out), &(base), &(d), (t), 1.0f)\n"
SH_F_TMP = fn("RwRGBA *out, const RwRGBAReal *base, const RwRGBAReal *d, f32 t", "",
              body=("    RwRGBAReal delta;\n" if False else "") +
              "    delta.red = d->red * t;\n    delta.green = d->green * t;\n    delta.blue = d->blue * t;\n    delta.alpha = d->alpha * t;\n"
              "    col.red = base->red + delta.red;\n    col.green = base->green + delta.green;\n"
              "    col.blue = base->blue + delta.blue;\n    col.alpha = base->alpha + delta.alpha;\n",
              decl="    RwRGBAReal delta;\n    RwRGBAReal col;\n") + \
    "#define FONTSHADE(out, base, d, t) FontShade(&(out), &(base), &(d), (t))\n"
SH_F_REAL = ("static void FontScale(RwRGBAReal *o, const RwRGBAReal *a, f32 s) {\n"
             "    o->red = a->red * s;\n    o->green = a->green * s;\n    o->blue = a->blue * s;\n    o->alpha = a->alpha * s;\n}\n"
             "static void FontAdd(RwRGBAReal *o, const RwRGBAReal *a, const RwRGBAReal *b) {\n"
             "    o->red = a->red + b->red;\n    o->green = a->green + b->green;\n    o->blue = a->blue + b->blue;\n    o->alpha = a->alpha + b->alpha;\n}\n"
             "static void FontToRGBA(RwRGBA *o, const RwRGBAReal *a) {\n"
             "    o->red = (u8)(RwInt32)a->red;\n    o->green = (u8)(RwInt32)a->green;\n    o->blue = (u8)(RwInt32)a->blue;\n    o->alpha = (u8)(RwInt32)a->alpha;\n}\n"
             "#define FONTSHADE(out, base, d, t)                 \\\n"
             "    do {                                           \\\n"
             "        RwRGBAReal col;                            \\\n"
             "        FontScale(&col, &(d), (t));                \\\n"
             "        FontAdd(&col, &(base), &col);              \\\n"
             "        FontToRGBA(&(out), &col);                  \\\n"
             "    } while (0)\n").replace("\\\\", chr(92))

REPL = {
    "cur": [],
    "sh_f": [(SHADE, SH_F)],
    "sh_f_nc": [(SHADE, SH_F_NC)],
    "sh_f_pr": [(SHADE, SH_F_PR)],
    "sh_f_tmp": [(SHADE, SH_F_TMP)],
    "sh_real": [(SHADE, SH_F_REAL)],
}
