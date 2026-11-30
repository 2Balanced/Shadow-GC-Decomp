"""Wave 43, round 8: SetMaterialAlpha's alpha in r6: an aggregate-initialised colour from the
material's fields and the data's alpha, and the fields as locals of their own."""
import itertools

SCORE = ["SetMaterialAlpha__FP10RpMaterialPv"]
SIG = [("alpha", r"^lbz\s+(r\d+),0\(r4\)")]
F = "static RpMaterial *SetMaterialAlpha(RpMaterial *material, void *data) {\n"
OLD = F + "    if (data != 0) {\n        material->color.alpha = *(u8 *)data;\n    }\n    return material;\n}\n"


def v(body):
    return [(OLD, F + "    if (data != 0) {\n" + body + "    }\n    return material;\n}\n")]


REPL = {
    "agg": v("        RwRGBA color = {material->color.red, material->color.green, material->color.blue, *(u8 *)data};\n"
             "        material->color = color;\n"),
    "agg_ptr": v("        RwRGBA *c = &material->color;\n"
                 "        RwRGBA color = {c->red, c->green, c->blue, *(u8 *)data};\n        *c = color;\n"),
    "agg_ptr2": v("        const RwRGBA *c = &material->color;\n"
                  "        RwRGBA color = {c->red, c->green, c->blue, *(u8 *)data};\n        material->color = color;\n"),
}
L = {
    "r": "        u8 red = material->color.red;\n",
    "g": "        u8 green = material->color.green;\n",
    "b": "        u8 blue = material->color.blue;\n",
    "a": "        u8 alpha = *(u8 *)data;\n",
}
S = {
    "r": "        material->color.red = red;\n",
    "g": "        material->color.green = green;\n",
    "b": "        material->color.blue = blue;\n",
    "a": "        material->color.alpha = alpha;\n",
}
for perm in itertools.permutations("rgba"):
    p = "".join(perm)
    REPL["loc_" + p] = v("".join(L[c] for c in perm) + "".join(S[c] for c in "rgba"))
