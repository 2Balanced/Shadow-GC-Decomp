"""Wave 43, round 7: SetMaterialAlpha's alpha in r6: the field-by-field colour of round 4 with the
data as a typed local (a pointer made from the void * parameter is a local of its own), in every
order of the assignments."""
import itertools

SCORE = ["SetMaterialAlpha__FP10RpMaterialPv"]
SIG = [("alpha", r"^lbz\s+(r\d+),0\(r\d+\)$")]
F = "static RpMaterial *SetMaterialAlpha(RpMaterial *material, void *data) {\n"
OLD = F + "    if (data != 0) {\n        material->color.alpha = *(u8 *)data;\n    }\n    return material;\n}\n"
FIELDS = {
    "r": "        color.red = material->color.red;\n",
    "g": "        color.green = material->color.green;\n",
    "b": "        color.blue = material->color.blue;\n",
    "a": "        color.alpha = *alpha;\n",
}
REPL = {}
for perm in itertools.permutations("rgba"):
    for where in ("top", "in"):
        decl = "    const u8 *alpha = (const u8 *)data;\n"
        if where == "top":
            body = decl + "    if (alpha != 0) {\n        RwRGBA color;\n"
        else:
            body = "    if (data != 0) {\n" + decl.replace("    ", "        ", 1) + "        RwRGBA color;\n"
        body += "".join(FIELDS[c] for c in perm) + "        material->color = color;\n    }\n    return material;\n}\n"
        REPL[where + "_" + "".join(perm)] = [(OLD, F + body)]
