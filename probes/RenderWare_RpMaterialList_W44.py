"""Wave 44, RenderWare/RpMaterialList: fn_8045B8EC, how the cursor's start is spelled (retail has
the material array in r0 and the scaled count in the cursor's register)."""
SYMBOLS = {"fn_8045B8EC": "s32 fn_8045B8EC(const RpMaterialList *matList, const RpMaterial *material) {"}
T = "    while (entry--, i-- > 0) {\n        if (*entry == material) {\n            return i;\n        }\n    }\n    return i;\n"
B = {
 "cur": "    s32 i = matList->numMaterials;\n    RpMaterial **entry = matList->materials + i;\n" + T,
 "amp": "    s32 i = matList->numMaterials;\n    RpMaterial **entry = &matList->materials[i];\n" + T,
 "rev": "    s32 i = matList->numMaterials;\n    RpMaterial **entry = i + matList->materials;\n" + T,
 "two": "    s32 i = matList->numMaterials;\n    RpMaterial **entry = matList->materials;\n    entry += i;\n" + T,
 "entry_first": "    RpMaterial **entry = matList->materials;\n    s32 i = matList->numMaterials;\n    entry += i;\n" + T,
 "decl_swap": "    RpMaterial **entry;\n    s32 i;\n\n    i = matList->numMaterials;\n    entry = matList->materials + i;\n" + T,
 "byte": "    s32 i = matList->numMaterials;\n    RpMaterial **entry = (RpMaterial **)((u8 *)matList->materials + i * 4);\n" + T,
 "byte_rev": "    s32 i = matList->numMaterials;\n    RpMaterial **entry = (RpMaterial **)(i * 4 + (u8 *)matList->materials);\n" + T,
 "base": "    s32 i = matList->numMaterials;\n    RpMaterial **base = matList->materials;\n    RpMaterial **entry = base + i;\n" + T,
 "n": "    s32 n = matList->numMaterials;\n    RpMaterial **entry = matList->materials + n;\n    s32 i = n;\n" + T,
 "n2": "    s32 n = matList->numMaterials;\n    s32 i = n;\n    RpMaterial **entry = matList->materials + n;\n" + T,
}
BODIES = {"fn_8045B8EC": B}
