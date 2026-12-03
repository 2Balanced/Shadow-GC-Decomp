"""Wave 51 (R1): fn_8045066C rewritten after fn_8044F740 (the same bone-slot map, the mesh's
indices and count in a record)."""
import os
SCORE = ["fn_8045066C"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpSkinGameCube.c"), encoding="utf-8").read()
_a = _src.index("u32 fn_8045066C(u32 *object, u32 *descriptor, u32 index) {")
FN = _src[_a:_src.index("\n}\n", _a) + 3]
NEW = open(os.path.join(os.path.dirname(__file__), "..", "build", "t", "new066c.c"), encoding="utf-8").read()
TY = "typedef struct SkinMeshIndices {\n    u16 *indices;\n    u32 numIndices;\n} SkinMeshIndices;\n\n"
CALL = "fn_8045066C((u32 *)record, descriptor + 4, vertex)"
REPL = {"new": [(FN, TY + NEW), (CALL, "(u32)fn_8045066C((R2Skin *)record, (SkinMeshIndices *)(descriptor + 4), vertex)")]}
N2 = NEW.replace("        s32 numRuns = meshes", "        u32 numRuns = meshes")
REPL["u32runs"] = [(FN, TY + N2), REPL["new"][1]]
N3 = N2.replace("        u32 numRuns = meshes", "        u32 numRuns = meshes").replace("        s32 k;\n", "        u32 k;\n")
REPL["u32k"] = [(FN, TY + N3), REPL["new"][1]]
for nm, base in (("r", N2), ("rk", N3)):
    v = base.replace("    u16 *result;\n    u32 i;\n", "    u16 *result;\n")
    v = v.replace("        result = lbl_805F15B4->memAlloc(mesh->numIndices * 2, SKIN_HINT);\n        for (i = 0;", "        u32 i;\n\n        result = lbl_805F15B4->memAlloc(mesh->numIndices * 2, SKIN_HINT);\n        for (i = 0;")
    REPL[nm + "_blk"] = [(FN, TY + v.replace("        u8 bones[10];\n", "        u8 bones[10];\n        u32 i;\n", 1).replace("        u32 i;\n\n        result = lbl_805F15B4->memAlloc(mesh->numIndices * 2, SKIN_HINT);\n        for (i = 0; i < mesh->numIndices; i++) {\n            u32 b;\n\n            for (b = 0; b < 10;", "        result = lbl_805F15B4->memAlloc(mesh->numIndices * 2, SKIN_HINT);\n        for (i = 0; i < mesh->numIndices; i++) {\n            u32 b;\n\n            for (b = 0; b < 10;")), REPL["new"][1]]
    REPL[nm + "_s32"] = [(FN, TY + base.replace("    u32 i;\n", "    s32 i;\n", 1).replace("i < mesh->numIndices", "i < (s32)mesh->numIndices")), REPL["new"][1]]
import itertools as _it
for p in ("opt_propagation", "opt_common_subs", "opt_lifetimes", "opt_loop_invariants", "opt_strength_reduction", "opt_dead_assignments"):
    REPL["u32runs_" + p] = [(FN, TY + "#pragma %s off\n" % p + N2 + "#pragma %s reset\n" % p), REPL["new"][1]]
# first-branch loop variants
V = N2.replace("        result = lbl_805F15B4->memAlloc(mesh->numIndices * 2, SKIN_HINT);\n        for (i = 0; i < mesh->numIndices; i++) {\n            u32 b;\n\n            for (b = 0; b < 10;",
               "        result = lbl_805F15B4->memAlloc(mesh->numIndices * 2, SKIN_HINT);\n        i = 0;\n        for (; i < mesh->numIndices; i++) {\n            u32 b;\n\n            for (b = 0; b < 10;")
REPL["u32runs_iset"] = [(FN, TY + V), REPL["new"][1]]
V = N2.replace("    u16 *result;\n    u32 i;\n", "    u32 i;\n    u16 *result;\n")
REPL["u32runs_iorder"] = [(FN, TY + V), REPL["new"][1]]
V = N2.replace("        u8 *cursor = bones;\n", "        u8 *cursor;\n").replace("        s32 k;\n\n        for (k = 0;", "        s32 k;\n\n        cursor = bones;\n        for (k = 0;")
REPL["u32runs_cur"] = [(FN, TY + V), REPL["new"][1]]
ELSE_OLD = "    } else {\n        result = lbl_805F15B4->memAlloc(mesh->numIndices * 2, SKIN_HINT);\n        for (i = 0; i < mesh->numIndices; i++) {"
ELSE_NEW = "    } else {\n        u32 n;\n\n        result = lbl_805F15B4->memAlloc(mesh->numIndices * 2, SKIN_HINT);\n        for (n = 0; n < mesh->numIndices; n++) {"
assert ELSE_OLD in N2
E = N2.replace(ELSE_OLD, ELSE_NEW)
ei = E.index(ELSE_NEW)
E = E[:ei] + E[ei:].replace("skin->indices[mesh->indices[i]]", "skin->indices[mesh->indices[n]]").replace("result[i] = b * 3", "result[n] = b * 3")
REPL["elseblk"] = [(FN, TY + E), REPL["new"][1]]
FIRST_OLD = "        result = lbl_805F15B4->memAlloc(mesh->numIndices * 2, SKIN_HINT);\n        for (i = 0; i < mesh->numIndices; i++) {\n            u32 b;\n\n            for (b = 0; b < 10;"
FIRST_NEW = "        result = lbl_805F15B4->memAlloc(mesh->numIndices * 2, SKIN_HINT);\n        for (n = 0; n < mesh->numIndices; n++) {\n            u32 b;\n\n            for (b = 0; b < 10;"
F = N2.replace(FIRST_OLD, FIRST_NEW).replace("        u8 bones[10];\n", "        u8 bones[10];\n        u32 n;\n", 1)
fi = F.index(FIRST_NEW); fe = F.index("    } else {")
F = F[:fi] + F[fi:fe].replace("mesh->indices[i]]", "mesh->indices[n]]").replace("result[i] = b * 3", "result[n] = b * 3") + F[fe:]
REPL["firstblk"] = [(FN, TY + F), REPL["new"][1]]
K = N3.replace("        u32 k;\n", "").replace("for (k = 0; k < numRuns; k++)", "for (i = 0; i < numRuns; i++)").replace("[k * 2 + first]", "[i * 2 + first]").replace("[k * 2 + first + 1]", "[i * 2 + first + 1]")
REPL["kisi"] = [(FN, TY + K), REPL["new"][1]]
# another earlier web: j loop with i? keep k, but i used before (i = 0 dummy)
