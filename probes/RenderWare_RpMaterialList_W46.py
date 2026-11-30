"""Wave 46 (r1): fn_8045B8EC, colour order of the material array against the scaled count."""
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
V = {}
for t in ("s32", "u32"):
    V["mo_" + t] = "    RpMaterial **materials = matList->materials;\n    s32 i = matList->numMaterials;\n    %s off = i * sizeof(RpMaterial *);\n    RpMaterial **entry = (RpMaterial **)((u8 *)materials + off);\n" % t + LOOP
    V["imo_" + t] = "    s32 i = matList->numMaterials;\n    RpMaterial **materials = matList->materials;\n    %s off = i * sizeof(RpMaterial *);\n    RpMaterial **entry = (RpMaterial **)((u8 *)materials + off);\n" % t + LOOP
    V["iom_" + t] = "    s32 i = matList->numMaterials;\n    %s off = i * sizeof(RpMaterial *);\n    RpMaterial **materials = matList->materials;\n    RpMaterial **entry = (RpMaterial **)((u8 *)materials + off);\n" % t + LOOP
    V["mo2_" + t] = "    RpMaterial **materials;\n    %s off;\n    s32 i;\n    RpMaterial **entry;\n    i = matList->numMaterials;\n    off = i * sizeof(RpMaterial *);\n    materials = matList->materials;\n    entry = (RpMaterial **)((u8 *)materials + off);\n" % t + LOOP
V["ent_m"] = "    s32 i = matList->numMaterials;\n    RpMaterial **materials;\n    RpMaterial **entry = (RpMaterial **)(i * sizeof(RpMaterial *));\n    materials = matList->materials;\n    entry = (RpMaterial **)((u8 *)materials + (u32)entry);\n" + LOOP
V["ent_m2"] = "    s32 i = matList->numMaterials;\n    RpMaterial **entry = (RpMaterial **)(i * sizeof(RpMaterial *));\n    entry = (RpMaterial **)((u32)matList->materials + (u32)entry);\n" + LOOP
V["mcomma"] = "    s32 i;\n    RpMaterial **materials = matList->materials;\n    RpMaterial **entry = materials + (i = matList->numMaterials);\n" + LOOP
REPL = {k: [(F, v)] for k, v in V.items()}
