"""Wave 42, RenderWare/RpMaterialList: fn_8045B8EC, the count read twice."""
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
"a": """    RpMaterial **entry = matList->materials + matList->numMaterials;
    s32 i = matList->numMaterials;
    while (entry--, i-- > 0) {
        if (*entry == material) {
            return i;
        }
    }
    return i;
""",
"b": """    s32 i = matList->numMaterials;
    RpMaterial **entry = matList->materials + matList->numMaterials;
    while (entry--, i-- > 0) {
        if (*entry == material) {
            return i;
        }
    }
    return i;
""",
"c": """    s32 i;
    RpMaterial **entry;

    entry = matList->materials + matList->numMaterials;
    i = matList->numMaterials;
    while (entry--, i-- > 0) {
        if (*entry == material) {
            return i;
        }
    }
    return i;
""",
"d": """    RpMaterial **entry;
    s32 i;

    entry = &matList->materials[matList->numMaterials];
    i = matList->numMaterials;
    while (i-- > 0) {
        if (*--entry == material) {
            return i;
        }
    }
    return i;
""",
}
REPL = {k: [(F, v)] for k, v in V.items()}
H = """static inline s32 MaterialListFindN(RpMaterial *const *materials, s32 i, const RpMaterial *material) {
    RpMaterial *const *entry = materials + i;
    while (entry--, i-- > 0) {
        if (*entry == material) {
            return i;
        }
    }
    return i;
}

"""
H2 = """static inline RpMaterial **MaterialListEnd(const RpMaterialList *matList) {
    return matList->materials + matList->numMaterials;
}

"""
SIG = "s32 fn_8045B8EC(const RpMaterialList *matList, const RpMaterial *material) {"
REPL = {
 "h1": [(F, "    return MaterialListFind1(matList->materials, matList->numMaterials, material);\n"), (SIG, H.replace("FindN", "Find1") + SIG)],
 "h2": [(F, """    RpMaterial **entry = MaterialListEnd(matList);
    s32 i = matList->numMaterials;
    while (entry--, i-- > 0) {
        if (*entry == material) {
            return i;
        }
    }
    return i;
"""), (SIG, H2 + SIG)],
 "h3": [(F, """    s32 i = matList->numMaterials;
    RpMaterial **entry = MaterialListEnd(matList);
    while (entry--, i-- > 0) {
        if (*entry == material) {
            return i;
        }
    }
    return i;
"""), (SIG, H2 + SIG)],
}
