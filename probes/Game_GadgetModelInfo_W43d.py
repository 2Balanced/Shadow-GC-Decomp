"""Wave 43, round 3: SetMaterialAlpha's alpha in r6. SetMaterialColor, right behind it in retail,
builds a scalarised RwRGBA (alpha r5, green r6, blue r7, red r0); here the colour is built field
by field from the material's own, in several orders."""
SCORE = ["SetMaterialAlpha__FP10RpMaterialPv"]
SIG = [("alpha", r"^lbz\s+(r\d+),0\(r4\)")]
F = "static RpMaterial *SetMaterialAlpha(RpMaterial *material, void *data) {\n"
OLD = F + "    if (data != 0) {\n        material->color.alpha = *(u8 *)data;\n    }\n    return material;\n}\n"


def v(body):
    return [(OLD, F + "    if (data != 0) {\n" + body + "    }\n    return material;\n}\n")]


R = "        color.red = material->color.red;\n"
G = "        color.green = material->color.green;\n"
B = "        color.blue = material->color.blue;\n"
A = "        color.alpha = *(u8 *)data;\n"
D = "        RwRGBA color;\n"
S = "        material->color = color;\n"
REPL = {
    "rgba": v(D + R + G + B + A + S),
    "argb": v(D + A + R + G + B + S),
    "agbr": v(D + A + G + B + R + S),
    "garb": v(D + G + A + R + B + S),
    "rgab": v(D + R + G + A + B + S),
    "alpha_only_store": v(D + R + G + B + A + "        material->color.alpha = color.alpha;\n"),
    "src_ptr": v("        const RwRGBA *src = &material->color;\n" + D +
                 "        color.red = src->red;\n        color.green = src->green;\n        color.blue = src->blue;\n" + A + S),
}
