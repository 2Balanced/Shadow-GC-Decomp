"""Wave 43, round 9: SetMaterialAlpha's alpha in r6. Retail's SetMaterialColor (alpha, red, green,
blue assigned from the state) gets alpha r5, red r0, green r6, blue r7: a third value in r6. Self-
copies of the material's colour vanish, but only some of them survive to register allocation
(round 4); here the colour is read through a const pointer from an inline getter, with the alpha
assigned third, and the copies made after a store to the colour so that they cannot be dropped
early."""
import itertools

SCORE = ["SetMaterialAlpha__FP10RpMaterialPv"]
SIG = [("alpha", r"^lbz\s+(r\d+),0\(r4\)")]
F = "static RpMaterial *SetMaterialAlpha(RpMaterial *material, void *data) {\n"
OLD = F + "    if (data != 0) {\n        material->color.alpha = *(u8 *)data;\n    }\n    return material;\n}\n"
GET = "static inline const RwRGBA *MaterialColor(const RpMaterial *m) {\n    return &m->color;\n}\n"


def v(body, helpers=GET):
    return [(OLD, helpers + F + "    if (data != 0) {\n" + body + "    }\n    return material;\n}\n")]


FIELD = {
    "r": "        color.red = src->red;\n",
    "g": "        color.green = src->green;\n",
    "b": "        color.blue = src->blue;\n",
    "a": "        color.alpha = *(u8 *)data;\n",
}
REPL = {}
for perm in itertools.permutations("rgba"):
    p = "".join(perm)
    REPL["get_" + p] = v("        const RwRGBA *src = MaterialColor(material);\n        RwRGBA color;\n" +
                         "".join(FIELD[c] for c in perm) + "        material->color = color;\n")
REPL["store_first"] = v("        material->color.alpha = *(u8 *)data;\n        RwRGBA color;\n"
                        "        color.red = material->color.red;\n        color.green = material->color.green;\n"
                        "        color.blue = material->color.blue;\n        color.alpha = material->color.alpha;\n"
                        "        material->color = color;\n", helpers="")
