"""Wave 43 (w5): fn_804A3DB0 (bump map): the second reload of the material data."""
SCORE = ["fn_804A3DB0"]
B2_OLD = """    if (envMap) {
        MatFXMaterialData *envData = MATFXMATERIALGETDATA(mesh->material);
        GXColor color;
        if (envData->data[1].u.env.coef < 1.0f) {
            color.a = (u8)(255.9f * envData->data[1].u.env.coef);
        } else {
            color.a = 0xFF;
        }
        GXSetTevKColor(0, color);
        fn_80398804(2, 0xFF, 0xFF, 0xFF);
        GXSetTevKAlphaSel(2, 0x1C);
        GXSetTevColorIn(2, 0xF, 1, 2, 0);
        GXSetTevColorOp(2, 0, 0, 0, 1, 0);
        if (envData->data[1].u.env.useFrameBufferAlpha) {
            GXSetTevAlphaIn(2, 7, 6, 0, 7);
        } else {
            GXSetTevAlphaIn(2, 6, 7, 7, 7);
        }
        GXSetTevAlphaOp(2, 0, 0, 0, 1, 0);
"""
BODY = """        GXColor color;
        if (E->coef < 1.0f) {
            color.a = (u8)(255.9f * E->coef);
        } else {
            color.a = 0xFF;
        }
        GXSetTevKColor(0, color);
        fn_80398804(2, 0xFF, 0xFF, 0xFF);
        GXSetTevKAlphaSel(2, 0x1C);
        GXSetTevColorIn(2, 0xF, 1, 2, 0);
        GXSetTevColorOp(2, 0, 0, 0, 1, 0);
        if (E->useFrameBufferAlpha) {
            GXSetTevAlphaIn(2, 7, 6, 0, 7);
        } else {
            GXSetTevAlphaIn(2, 6, 7, 7, 7);
        }
        GXSetTevAlphaOp(2, 0, 0, 0, 1, 0);
"""
REPL = {
    "envp": [(B2_OLD, "    if (envMap) {\n        MatFXEnvMapData *env = &MATFXMATERIALGETDATA(mesh->material)->data[1].u.env;\n" + BODY.replace("E->", "env->"))],
    "effp": [(B2_OLD, "    if (envMap) {\n        MatFXEffectData *env = &MATFXMATERIALGETDATA(mesh->material)->data[1];\n" + BODY.replace("E->", "env->u.env."))],
    "cenv": [(B2_OLD, "    if (envMap) {\n        const MatFXMaterialData *envData = MATFXMATERIALGETDATA(mesh->material);\n" + BODY.replace("E->", "envData->data[1].u.env."))],
    "colfirst": [(B2_OLD, "    if (envMap) {\n        GXColor color;\n        MatFXMaterialData *envData = MATFXMATERIALGETDATA(mesh->material);\n" + BODY.replace("        GXColor color;\n", "").replace("E->", "envData->data[1].u.env."))],
    "topdecl": [(B2_OLD, "    if (envMap) {\n        GXColor color;\n        envData = MATFXMATERIALGETDATA(mesh->material);\n" + BODY.replace("        GXColor color;\n", "").replace("E->", "envData->data[1].u.env.")),
                ("    s32 lastStage;\n", "    s32 lastStage;\n    MatFXMaterialData *envData;\n")],
    "topdecl0": [(B2_OLD, "    if (envMap) {\n        GXColor color;\n        envData = MATFXMATERIALGETDATA(mesh->material);\n" + BODY.replace("        GXColor color;\n", "").replace("E->", "envData->data[1].u.env.")),
                ("    MatFXMaterialData *data = MATFXMATERIALGETDATA(mesh->material);\n", "    MatFXMaterialData *envData;\n    MatFXMaterialData *data = MATFXMATERIALGETDATA(mesh->material);\n")],
}
