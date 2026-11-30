"""Wave 43, round 4: SetMaterialAlpha's alpha in r6. A local RwRGBA built from the material's own
colour with the alpha from the data, in every order of the four field assignments (the self-copies
of red, green and blue disappear after register allocation and only move the alpha's register)."""
import itertools

SCORE = ["SetMaterialAlpha__FP10RpMaterialPv"]
SIG = [("alpha", r"^lbz\s+(r\d+),0\(r4\)")]
F = "static RpMaterial *SetMaterialAlpha(RpMaterial *material, void *data) {\n"
OLD = F + "    if (data != 0) {\n        material->color.alpha = *(u8 *)data;\n    }\n    return material;\n}\n"
FIELDS = {
    "r": "        color.red = material->color.red;\n",
    "g": "        color.green = material->color.green;\n",
    "b": "        color.blue = material->color.blue;\n",
    "a": "        color.alpha = *(u8 *)data;\n",
}
REPL = {}
for perm in itertools.permutations("rgba"):
    body = "        RwRGBA color;\n" + "".join(FIELDS[c] for c in perm) + "        material->color = color;\n"
    REPL["".join(perm)] = [(OLD, F + "    if (data != 0) {\n" + body + "    }\n    return material;\n}\n")]
