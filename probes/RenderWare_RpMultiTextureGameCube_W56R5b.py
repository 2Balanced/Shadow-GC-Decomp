"""Wave 56 (R5): fn_804A6F8C's zero chain (retail li r6,0; mr r11,r6; mr r7,r6)."""
SCORE = ["fn_804A6F8C"]
src = open("src/RenderWare/RpMultiTextureGameCube.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
HEAD = "void fn_804A6F8C(RwGameCubeInstance *instance, RwGameCubeDisplayList *list,\n                 RwGameCubeVertexFormat *format) {\n"
a = src.index(HEAD)
b = src.index("\n}\n", a) + 3
F = src[a:b]
Z = "        gqrPos = gqrNbt = gqrUv = 0;\n"
assert Z in F
def prag(names, body):
    return "".join("#pragma %s off\n" % n for n in names) + body + "".join("#pragma %s reset\n" % n for n in names)
V = {
    "rev": "        gqrUv = gqrNbt = gqrPos = 0;\n",
    "seq": "        gqrPos = 0;\n        gqrNbt = gqrPos;\n        gqrUv = gqrPos;\n",
    "seq2": "        gqrPos = 0;\n        gqrNbt = gqrPos;\n        gqrUv = gqrNbt;\n",
    "seq3": "        gqrPos = 0;\n        gqrUv = gqrNbt = gqrPos;\n",
    "seq4": "        gqrPos = 0;\n        gqrNbt = gqrUv = gqrPos;\n",
}
REPL = {"zbase": []}
for k, v in V.items():
    REPL["z" + k] = [(F, F.replace(Z, v))]
    REPL["z" + k + "_prop"] = [(F, prag(["opt_propagation"], F.replace(Z, v)))]
