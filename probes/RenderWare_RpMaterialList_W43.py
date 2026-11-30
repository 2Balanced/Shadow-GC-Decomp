r'''RenderWare/RpMaterialList.c (wave 43): fn_8045B8EC (_rpMaterialListFindMaterialIndex): which
register takes the material array and which the scaled count.'''
OLD = '''    s32 i = matList->numMaterials;
    RpMaterial **entry = matList->materials + i;
'''
REPL = {
    "amp": [(OLD, "    s32 i = matList->numMaterials;\n    RpMaterial **entry = &matList->materials[i];\n")],
    "rev": [(OLD, "    s32 i = matList->numMaterials;\n    RpMaterial **entry = i + matList->materials;\n")],
    "local": [(OLD, "    s32 i = matList->numMaterials;\n    RpMaterial **materials = matList->materials;\n    RpMaterial **entry = materials + i;\n")],
    "local2": [(OLD, "    RpMaterial **materials = matList->materials;\n    s32 i = matList->numMaterials;\n    RpMaterial **entry = materials + i;\n")],
    "decl": [(OLD, "    RpMaterial **entry;\n    s32 i;\n    i = matList->numMaterials;\n    entry = matList->materials + i;\n")],
    "decl2": [(OLD, "    s32 i;\n    RpMaterial **entry;\n    entry = matList->materials + matList->numMaterials;\n    i = matList->numMaterials;\n")],
    "decl3": [(OLD, "    RpMaterial **entry = matList->materials + matList->numMaterials;\n    s32 i = matList->numMaterials;\n")],
    "decl4": [(OLD, "    s32 i = matList->numMaterials;\n    RpMaterial **entry = matList->materials + matList->numMaterials;\n")],
}
SCORE = ["fn_8045B8EC"]
F0 = '''s32 fn_8045B8EC(const RpMaterialList *matList, const RpMaterial *material) {
    s32 i = matList->numMaterials;
    RpMaterial **entry = matList->materials + i;
    while (entry--, i-- > 0) {
        if (*entry == material) {
            return i;
        }
    }
    return i;
}'''
FV = {
    "bytes": '''s32 fn_8045B8EC(const RpMaterialList *matList, const RpMaterial *material) {
    s32 i = matList->numMaterials;
    RpMaterial **entry = (RpMaterial **)((u8 *)matList->materials + i * sizeof(RpMaterial *));
    while (entry--, i-- > 0) {
        if (*entry == material) {
            return i;
        }
    }
    return i;
}''',
    "predec": '''s32 fn_8045B8EC(const RpMaterialList *matList, const RpMaterial *material) {
    s32 i = matList->numMaterials;
    RpMaterial **entry = matList->materials + i;
    while (i-- > 0) {
        if (*--entry == material) {
            return i;
        }
    }
    return i;
}''',
    "for": '''s32 fn_8045B8EC(const RpMaterialList *matList, const RpMaterial *material) {
    s32 i;
    RpMaterial **entry;
    for (i = matList->numMaterials, entry = &matList->materials[i]; entry--, i-- > 0;) {
        if (*entry == material) {
            return i;
        }
    }
    return i;
}''',
    "nonconst": F0.replace("const RpMaterialList *matList", "RpMaterialList *matList"),
    "nonconst_mat": F0.replace("const RpMaterial *material", "RpMaterial *material"),
}
for k, v in FV.items():
    REPL["f_" + k] = [(F0, v)]
