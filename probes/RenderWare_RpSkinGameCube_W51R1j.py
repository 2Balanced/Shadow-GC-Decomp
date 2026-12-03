"""Wave 51 (R1): fn_8044DE74: the used-bone loop's id, i and normals flag (retail i r16, flag r17,
id r18)."""
SCORE = ["fn_8044DE74"]
OLD = """        u32 id = 0;
        u32 i;

        for (i = 0; i < skin->numUsedBones; i++) {
            fn_8044DC4C((R2Matrix *)lbl_8056D708.matrixCache + skin->usedBones[i], id,
                        (node->flags >> 4) & 1);
            id += 3;
        }
"""
L = "        for (i = 0; i < skin->numUsedBones; i++) {\n            fn_8044DC4C((R2Matrix *)lbl_8056D708.matrixCache + skin->usedBones[i], id,\n                        (node->flags >> 4) & 1);\n            id += 3;\n        }\n"
REPL = {
 "swap": [(OLD, "        u32 i;\n        u32 id = 0;\n\n" + L)],
 "swap2": [(OLD, "        u32 i;\n        u32 id;\n\n        id = 0;\n" + L)],
 "s32id": [(OLD, "        u32 i;\n        s32 id = 0;\n\n" + L)],
 "forid": [(OLD, "        u32 id;\n        u32 i;\n\n        for (i = 0, id = 0; i < skin->numUsedBones; i++) {\n            fn_8044DC4C((R2Matrix *)lbl_8056D708.matrixCache + skin->usedBones[i], id,\n                        (node->flags >> 4) & 1);\n            id += 3;\n        }\n")],
 "foridsw": [(OLD, "        u32 i;\n        u32 id;\n\n        for (i = 0, id = 0; i < skin->numUsedBones; i++) {\n            fn_8044DC4C((R2Matrix *)lbl_8056D708.matrixCache + skin->usedBones[i], id,\n                        (node->flags >> 4) & 1);\n            id += 3;\n        }\n")],
 "foridsw2": [(OLD, "        u32 i;\n        u32 id;\n\n        for (id = 0, i = 0; i < skin->numUsedBones; i++) {\n            fn_8044DC4C((R2Matrix *)lbl_8056D708.matrixCache + skin->usedBones[i], id,\n                        (node->flags >> 4) & 1);\n            id += 3;\n        }\n")],
 "forid2": [(OLD, "        u32 id;\n        u32 i;\n\n        for (id = 0, i = 0; i < skin->numUsedBones; i++) {\n            fn_8044DC4C((R2Matrix *)lbl_8056D708.matrixCache + skin->usedBones[i], id,\n                        (node->flags >> 4) & 1);\n            id += 3;\n        }\n")],
}
import itertools
BASE = dict(REPL)
REPL = {}
FL = "(node->flags >> 4) & 1"
for k, v in BASE.items():
    REPL[k] = v
    for mode in ("loop", "dd", "all"):
        nv = []
        for a, b in v:
            if mode in ("loop", "all"):
                b = b.replace(FL, "(node->flags & 0x10) >> 4")
            nv.append((a, b))
        if mode in ("dd", "all"):
            nv.append(("            if (skin->maxWeights == 1 && skin->split.numMeshes != 0) {\n                fn_8044DD1C(skin, node->meshHeader->numMeshes - (remaining + 1),\n                            (node->flags >> 4) & 1);\n",
                       "            if (skin->maxWeights == 1 && skin->split.numMeshes != 0) {\n                fn_8044DD1C(skin, node->meshHeader->numMeshes - (remaining + 1),\n                            (node->flags & 0x10) >> 4);\n"))
        REPL[k + "_" + mode] = nv
