"""Wave 57 (R6): fn_8044DE74's used-bone loop (6 rows at wave 56: id and flag in each other's
registers, r17/r18). colsim on the traced graph, two nodes moved at once: the id numbered above the
counter and the inlined fn_8044DC4C's matrix pointer numbered below the id (the matrix address v160
at 32.3-36.3 with the id at 36.6). Both are declared block locals here; the kept source is variant
B2_ndim (0 rows). The matrix local alone (B1) gives the saved registers but creates the flag's
load after the matrix loads (3 volatile registers off); the matrix assigned inside the call's
argument list is dropped as a dead local. Unit @N of the 128.0f constant: 594 before, 592 kept
(retail @562)."""
import os, itertools
SCORE = ["fn_8044DE74"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpSkinGameCube.c"),
            encoding="utf-8", newline="").read().replace("\r\n", "\n")
_a = _src.index("    if (skin->maxWeights == 1 && skin->split.numMeshes == 0) {\n")
_b = _src.index("    if (node->flags & 0x84) {\n", _a)
KEPT = _src[_a:_b]
D = {"i": "        u32 i;\n", "d": "        u32 id;\n", "m": "        R2Matrix *matrix;\n",
     "n": "        s32 normals;\n"}
B0 = ("            fn_8044DC4C((R2Matrix *)lbl_8056D708.matrixCache + skin->usedBones[i], id,\n"
      "                        (node->flags >> 4) & 1);\n")
B1 = ("            matrix = (R2Matrix *)lbl_8056D708.matrixCache + skin->usedBones[i];\n"
      "            fn_8044DC4C(matrix, id, (node->flags >> 4) & 1);\n")
BA = ("            fn_8044DC4C(matrix = (R2Matrix *)lbl_8056D708.matrixCache + skin->usedBones[i], id,\n"
      "                        (node->flags >> 4) & 1);\n")
B2 = ("            normals = (node->flags >> 4) & 1;\n"
      "            matrix = (R2Matrix *)lbl_8056D708.matrixCache + skin->usedBones[i];\n"
      "            fn_8044DC4C(matrix, id, normals);\n")
B3 = ("            matrix = (R2Matrix *)lbl_8056D708.matrixCache + skin->usedBones[i];\n"
      "            normals = (node->flags >> 4) & 1;\n"
      "            fn_8044DC4C(matrix, id, normals);\n")


def UB(order, body):
    return ("    if (skin->maxWeights == 1 && skin->split.numMeshes == 0) {\n" +
            "".join(D[c] for c in order) +
            "\n        for (i = 0, id = 0; i < skin->numUsedBones; i++) {\n" + body +
            "            id += 3;\n        }\n    }\n")


REPL = {"old_id": [(KEPT, UB("id", B0))], "old_di": [(KEPT, UB("di", B0))]}
for o in ["dim", "dmi", "idm", "mdi", "imd"]:
    REPL["B1_" + o] = [(KEPT, UB(o, B1))]
for o in ["dim", "dmi"]:
    REPL["BA_" + o] = [(KEPT, UB(o, BA))]
for p in itertools.permutations("dimn"):
    o = "".join(p)
    REPL["B2_" + o] = [(KEPT, UB(o, B2))]
    REPL["B3_" + o] = [(KEPT, UB(o, B3))]
