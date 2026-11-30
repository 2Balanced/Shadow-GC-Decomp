"""Wave 43, round 6 of fn_80470C54: the flat colour as an inline function (retail loads green r6,
blue r5, alpha r3, red r0, then stores red to alpha), and the shading as an inline function."""
import os

SCORE = ["fn_80470C54"]
BS = chr(92)
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dFont.c"),
            encoding="utf-8").read()
_a = _src.index("#define FONTFLAT")
_b = _src.index("/* Shows `string` with a bitmap font")
FLAT = _src[_a:_b]
_c = _src.index("#define FONTSHADE")
SHADE = _src[_c:_a]

F4 = ("static void FontSetRGBA(RwRGBA *out, RwUInt8 red, RwUInt8 green, RwUInt8 blue, RwUInt8 alpha) {\n"
      "    out->red = red;\n    out->green = green;\n    out->blue = blue;\n    out->alpha = alpha;\n}\n"
      "#define FONTFLAT(out, in) FontSetRGBA(&(out), (in).red, (in).green, (in).blue, (in).alpha)\n\n")
F4I = F4.replace("static void", "static inline void")
F2 = ("static void FontCopyRGBA(RwRGBA *out, const RwRGBA *in) {\n"
      "    out->red = in->red;\n    out->green = in->green;\n    out->blue = in->blue;\n    out->alpha = in->alpha;\n}\n"
      "#define FONTFLAT(out, in) FontCopyRGBA(&(out), &(in))\n\n")
F2L = ("static void FontCopyRGBA(RwRGBA *out, const RwRGBA *in) {\n"
       "    RwUInt8 r = in->red;\n    RwUInt8 g = in->green;\n    RwUInt8 b = in->blue;\n    RwUInt8 a = in->alpha;\n\n"
       "    out->red = r;\n    out->green = g;\n    out->blue = b;\n    out->alpha = a;\n}\n"
       "#define FONTFLAT(out, in) FontCopyRGBA(&(out), &(in))\n\n")
F4S = ("static void FontSetRGBA(RwIm3DVertex *vert, RwUInt8 red, RwUInt8 green, RwUInt8 blue, RwUInt8 alpha) {\n"
       "    vert->color.red = red;\n    vert->color.green = green;\n    vert->color.blue = blue;\n    vert->color.alpha = alpha;\n}\n"
       "#define FONTFLAT(out, in) FontSetRGBA((RwIm3DVertex *)((u8 *)&(out) - 0x18), (in).red, (in).green, (in).blue, (in).alpha)\n\n")

SH_F = ("static void FontShade(RwRGBA *out, const RwRGBAReal *base, const RwRGBAReal *d, f32 t) {\n"
        "    RwRGBAReal col;\n\n"
        "    col.red = d->red * t;\n    col.green = d->green * t;\n    col.blue = d->blue * t;\n    col.alpha = d->alpha * t;\n"
        "    col.red = base->red + col.red;\n    col.green = base->green + col.green;\n"
        "    col.blue = base->blue + col.blue;\n    col.alpha = base->alpha + col.alpha;\n"
        "    out->red = (u8)(RwInt32)col.red;\n    out->green = (u8)(RwInt32)col.green;\n"
        "    out->blue = (u8)(RwInt32)col.blue;\n    out->alpha = (u8)(RwInt32)col.alpha;\n}\n"
        "#define FONTSHADE(out, base, d, t) FontShade(&(out), &(base), &(d), (t))\n")

REPL = {
    "cur": [],
    "f4": [(FLAT, F4)],
    "f4i": [(FLAT, F4I)],
    "f2": [(FLAT, F2)],
    "f2l": [(FLAT, F2L)],
    "sh_f": [(SHADE, SH_F)],
    "sh_f_f4": [(SHADE, SH_F), (FLAT, F4)],
    "sh_f_f2": [(SHADE, SH_F), (FLAT, F2)],
}
