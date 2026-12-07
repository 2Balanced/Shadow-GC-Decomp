"""Wave 56 (R5): fn_804A6F8C under optimize_for_size (retail colours the long-lived values in
ascending spill-cost order, as if its costs had no loop weights: -O4,s's)."""
SCORE = ["fn_804A6F8C"]
src = open("src/RenderWare/RpMultiTextureGameCube.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
HEAD = "void fn_804A6F8C(RwGameCubeInstance *instance, RwGameCubeDisplayList *list,\n                 RwGameCubeVertexFormat *format) {\n"
a = src.index(HEAD)
b = src.index("\n}\n", a) + 3
F = src[a:b]
REPL = {
    "ysize": [(F, "#pragma optimize_for_size on\n" + F + "#pragma optimize_for_size reset\n")],
    "ysizeall": [("#include <dolphin/types.h>\n", "#pragma optimize_for_size on\n#include <dolphin/types.h>\n")],
}
