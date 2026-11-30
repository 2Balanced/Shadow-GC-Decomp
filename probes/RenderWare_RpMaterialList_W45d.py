"""Wave 45 (w1), RpMaterialList fn_8045B924: the size helper without a size variable."""
SCORE = ["fn_8045B924", "fn_8045B7AC"]
OLD = """        RpMaterial **materials;
        u32 size = space * sizeof(RpMaterial *);
        if (matList->materials != NULL) {
            materials = (RpMaterial **)RwRealloc(matList->materials, size, 0x1030008);
        } else {
            materials = (RpMaterial **)RwMalloc(size, 0x1030008);
        }
        if (materials == NULL) {
            RWERROR((E_RW_NOMEM, size));
"""
NEW = OLD.replace("        u32 size = space * sizeof(RpMaterial *);\n", "").replace(", size, 0x", ", space * sizeof(RpMaterial *), 0x").replace("RwMalloc(size,", "RwMalloc(space * sizeof(RpMaterial *),").replace("E_RW_NOMEM, size", "E_RW_NOMEM, space * sizeof(RpMaterial *)")
REPL = {"nosize": [(OLD, NEW)],
        "spacecopy": [(OLD, OLD.replace("        u32 size = space * sizeof(RpMaterial *);\n", "        u32 size;\n        size = space * sizeof(RpMaterial *);\n"))]}
