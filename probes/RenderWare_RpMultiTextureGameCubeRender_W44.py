"""Wave 44 (w5): fn_804A62E4: the zeroed translation column as three statements (retail stores
rows 0, 1, 2), the matrix parameter copied into a local, the loop element and an explicit offset as
locals of the function, with and without copy propagation.
Retail: body r31, textureFlags r30, instance r29, element r28, i r27, its stride r26, matrix r25."""
import itertools
SCORE = ["fn_804A62E4"]
SIG = "u8 *fn_804A62E4(u8 *instance, u32 numTextures, u8 *textureFlags, RwMatrix *matrix) {"
Z = "                rwMtx[0][3] = rwMtx[1][3] = rwMtx[2][3] = 0.0f;\n"
Z3 = "                rwMtx[0][3] = 0.0f;\n                rwMtx[1][3] = 0.0f;\n                rwMtx[2][3] = 0.0f;\n"
DECL = "    GcnMatInstanceBody *body = (GcnMatInstanceBody *)fn_804A60D0(instance);\n    s32 colorChannel;\n    s32 i;\n"
END = "    return instance;\n}\n"
def prag(pairs, on):
    if not on:
        return pairs
    return pairs + [(SIG, "#pragma opt_propagation off\n" + SIG), (END, END + "#pragma opt_propagation reset\n")]
MUSE = [("        if (matrix != NULL) {\n            m = fn_8047EBB8(&product, matrix, &lbl_805E31CC);", "        if (ltm != NULL) {\n            m = fn_8047EBB8(&product, ltm, &lbl_805E31CC);"),
        ("fn_804A6170(element->unk00[1], matrix, &sourceMtx)", "fn_804A6170(element->unk00[1], ltm, &sourceMtx)"),
        ("fn_804A6170(element->unk00[1], matrix, &indSourceMtx)", "fn_804A6170(element->unk00[1], ltm, &indSourceMtx)")]
REPL = {}
for p in (0, 1):
    REPL["z3_%d" % p] = prag([(Z, Z3)], p)
    for nm, d in (("ltmA", "    RwMatrix *ltm = matrix;\n" + DECL), ("ltmB", DECL + "    RwMatrix *ltm = matrix;\n"),
                  ("ltmC", DECL.replace("    s32 colorChannel;\n", "    RwMatrix *ltm = matrix;\n    s32 colorChannel;\n"))):
        REPL["%s_%d" % (nm, p)] = prag([(Z, Z3), (DECL, d)] + MUSE, p)
    # the element pointers as locals of the function
    for nm, d in (("elA", DECL + "    GcnMatElementC *elementC;\n"), ("elB", DECL.replace("    s32 i;\n", "    GcnMatElementC *elementC;\n    s32 i;\n")),
                  ("elC", "    GcnMatElementC *elementC;\n" + DECL)):
        REPL["%s_%d" % (nm, p)] = prag([(Z, Z3), (DECL, d), ("        GcnMatElementC *element = &body->arrayC[i];\n", "        GcnMatElementC *element;\n        elementC = &body->arrayC[i];\n        element = elementC;\n")], p)
