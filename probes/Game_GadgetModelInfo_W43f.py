"""Wave 43, round 5: SetMaterialAlpha's alpha in r6. Self-copies of the colour's other fields
vanish after register allocation but still take registers (round 4 moved the alpha to r4); here
they are copied before the test, or stored in other orders, or only some of them."""
import itertools

SCORE = ["SetMaterialAlpha__FP10RpMaterialPv"]
SIG = [("alpha", r"^lbz\s+(r\d+),0\(r4\)")]
F = "static RpMaterial *SetMaterialAlpha(RpMaterial *material, void *data) {\n"
OLD = F + "    if (data != 0) {\n        material->color.alpha = *(u8 *)data;\n    }\n    return material;\n}\n"
LD = {
    "r": "    color.red = material->color.red;\n",
    "g": "    color.green = material->color.green;\n",
    "b": "    color.blue = material->color.blue;\n",
}
ST = {
    "r": "        material->color.red = color.red;\n",
    "g": "        material->color.green = color.green;\n",
    "b": "        material->color.blue = color.blue;\n",
    "a": "        material->color.alpha = color.alpha;\n",
}
REPL = {}
# fields copied before the test, the alpha and the stores inside it
for perm in ["rgb", "rg", "gb", "rb", "r", "g", "b"]:
    for store in ["struct", "a_first", "a_last"]:
        body = "    RwRGBA color;\n" + "".join(LD[c].replace("    ", "    ", 1) for c in perm)
        body += "    if (data != 0) {\n        color.alpha = *(u8 *)data;\n"
        if store == "struct":
            body += "        material->color = color;\n"
        elif store == "a_first":
            body += ST["a"] + "".join(ST[c] for c in perm)
        else:
            body += "".join(ST[c] for c in perm) + ST["a"]
        body += "    }\n    return material;\n}\n"
        REPL[f"pre_{perm}_{store}"] = [(OLD, F + body)]
# copied inside, stored field by field with the alpha first
for perm in ["rgb", "rg", "gb", "rb"]:
    body = "    if (data != 0) {\n        RwRGBA color;\n" + "".join("    " + LD[c] for c in perm)
    body += "        color.alpha = *(u8 *)data;\n" + ST["a"] + "".join(ST[c] for c in perm)
    body += "    }\n    return material;\n}\n"
    REPL[f"in_{perm}_afirst"] = [(OLD, F + body)]
# a copy of the colour before the test, the alpha assigned conditionally, stored after
REPL["cond_alpha"] = [(OLD, F + "    RwRGBA color;\n" + LD["r"] + LD["g"] + LD["b"] +
                       "    color.alpha = material->color.alpha;\n    if (data != 0) {\n        color.alpha = *(u8 *)data;\n    }\n"
                       "    material->color = color;\n    return material;\n}\n")]
