"""Wave 46 (r1): fn_8045B8EC as an indexed loop (strength-reduced pointer)."""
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
V = {
 "idx": "    s32 i = matList->numMaterials;\n    while (i-- > 0) {\n        if (matList->materials[i] == material) {\n            return i;\n        }\n    }\n    return i;\n",
 "idx_m": "    s32 i = matList->numMaterials;\n    RpMaterial **materials = matList->materials;\n    while (i-- > 0) {\n        if (materials[i] == material) {\n            return i;\n        }\n    }\n    return i;\n",
 "idx_m0": "    RpMaterial **materials = matList->materials;\n    s32 i = matList->numMaterials;\n    while (i-- > 0) {\n        if (materials[i] == material) {\n            return i;\n        }\n    }\n    return i;\n",
 "idx_for": "    s32 i;\n    for (i = matList->numMaterials; i-- > 0;) {\n        if (matList->materials[i] == material) {\n            break;\n        }\n    }\n    return i;\n",
}
REPL = {k: [(F, v)] for k, v in V.items()}
