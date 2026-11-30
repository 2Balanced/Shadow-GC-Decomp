"""Wave 45 (w1): fn_8045B8EC, the material array in r0 and the scaled count in r5."""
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
LOOP = """    while (entry--, i-- > 0) {
        if (*entry == material) {
            return i;
        }
    }
    return i;
"""
V = {
 "entry_count": "    RpMaterial **entry = &matList->materials[matList->numMaterials];\n    s32 i = matList->numMaterials;\n" + LOOP,
 "entry_count2": "    RpMaterial **entry = matList->materials + matList->numMaterials;\n    s32 i = matList->numMaterials;\n" + LOOP,
 "assign_in": "    s32 i;\n    RpMaterial **entry = matList->materials + (i = matList->numMaterials);\n" + LOOP,
 "u32i": F.replace("s32 i = matList", "u32 i = matList").replace("i-- > 0", "(s32)i-- > 0"),
 "off": "    s32 i = matList->numMaterials;\n    u32 off = i * sizeof(RpMaterial *);\n    RpMaterial **entry = (RpMaterial **)((u8 *)matList->materials + off);\n" + LOOP,
 "off2": "    s32 i = matList->numMaterials;\n    s32 off = i * 4;\n    RpMaterial **entry = matList->materials;\n    entry = (RpMaterial **)((u8 *)entry + off);\n" + LOOP,
 "neg": "    s32 i = matList->numMaterials;\n    RpMaterial **entry = matList->materials - 1 + i;\n    while (i-- > 0) {\n        if (*entry == material) {\n            return i;\n        }\n        entry--;\n    }\n    return i;\n",
 "neg2": "    s32 i = matList->numMaterials;\n    RpMaterial **entry = matList->materials + i - 1;\n    while (i-- > 0) {\n        if (*entry-- == material) {\n            return i;\n        }\n    }\n    return i;\n",
 "for": "    s32 i;\n    RpMaterial **entry;\n    for (i = matList->numMaterials - 1, entry = &matList->materials[i]; i >= 0; i--, entry--) {\n        if (*entry == material) {\n            return i;\n        }\n    }\n    return i;\n",
 "for2": "    s32 i;\n    for (i = matList->numMaterials - 1; i >= 0; i--) {\n        if (matList->materials[i] == material) {\n            return i;\n        }\n    }\n    return -1;\n",
 "dowhile": "    s32 i = matList->numMaterials;\n    RpMaterial **entry = matList->materials + i;\n    while (i-- > 0) {\n        if (*--entry == material) break;\n    }\n    return i;\n",
}
REPL = {k: [(F, v)] for k, v in V.items()}
