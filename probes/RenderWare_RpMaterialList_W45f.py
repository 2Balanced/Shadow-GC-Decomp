"""Wave 45 (w1): fn_8045B8EC with int counters and the field types of the list."""
SCORE = ["fn_8045B8EC"]
F = """    s32 i = matList->numMaterials;
    RpMaterial **entry = matList->materials + i;
    while (entry--, i-- > 0) {
        if (*entry == material) {
            return i;
        }
    }
    return i;
"""
V = {}
for t in ("int", "s32", "u32"):
    V["%s_cnt" % t] = F.replace("s32 i = matList->numMaterials;", "%s i = matList->numMaterials;" % t).replace("i-- > 0", "(s32)i-- > 0" if t == "u32" else "i-- > 0")
    V["%s_entry_first" % t] = "    RpMaterial **entry = matList->materials + matList->numMaterials;\n    %s i = matList->numMaterials;\n" % t + F.split("\n", 2)[2]
V["arr_local"] = "    RpMaterial **materials = matList->materials;\n    s32 i = matList->numMaterials;\n    RpMaterial **entry = &materials[i];\n" + F.split("\n", 2)[2]
V["arr_local2"] = "    s32 i = matList->numMaterials;\n    RpMaterial **materials = matList->materials;\n    RpMaterial **entry = materials + i;\n" + F.split("\n", 2)[2]
V["while_i"] = "    int i = matList->numMaterials;\n    while (i-- > 0) {\n        if (matList->materials[i] == material) {\n            return i;\n        }\n    }\n    return i;\n"
V["sig"] = None
REPL = {k: [(F, v)] for k, v in V.items() if v}
REPL["sig_int"] = [("s32 fn_8045B8EC(const RpMaterialList *matList, const RpMaterial *material) {", "int fn_8045B8EC(const RpMaterialList *matList, const RpMaterial *material) {"), (F, F.replace("s32 i", "int i"))]
REPL = {
 "u32arith": [(F, F.replace("matList->materials + i;", "(RpMaterial **)((u32)matList->materials + i * sizeof(RpMaterial *));"))],
 "u32arith2": [(F, F.replace("matList->materials + i;", "(RpMaterial **)(i * sizeof(RpMaterial *) + (u32)matList->materials);"))],
 "u32arith3": [(F, F.replace("matList->materials + i;", "(RpMaterial **)((u32)matList->materials + (i << 2));"))],
}
SCORE = ["fn_8045B8EC", "fn_8045B924", "fn_8045B7AC", "fn_8045B6F0"]
REPL = {}
HDR = {
 "h_int": {"Game/rw/r3.h": [("    RpMaterial **materials;\n    s32 numMaterials;\n    s32 space;\n", "    RpMaterial **materials;\n    int numMaterials;\n    s32 space;\n")]},
 "h_int2": {"Game/rw/r3.h": [("    RpMaterial **materials;\n    s32 numMaterials;\n    s32 space;\n", "    RpMaterial **materials;\n    int numMaterials;\n    int space;\n")]},
}
