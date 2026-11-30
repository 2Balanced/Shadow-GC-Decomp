"""Wave 43 (w5): fn_804A3DB0 (bump map): the environment map's material data as an inline
function's parameter (a compiler temporary) instead of a named local."""
SCORE = ["fn_804A3DB0"]
B1_OLD = """    if (envMap) {
        MatFXMaterialData *envData = MATFXMATERIALGETDATA(mesh->material);
        fn_80499C38(envData->data[1].u.env.texture, 1);
        MatFXLoadEnvMapMatrix(envMtx, objectMatrix, envData->data[1].u.env.frame, 0x21);
"""
B1_NEW = """    if (envMap) {
        MatFXSetEnvMapTexture(envMtx, objectMatrix, &MATFXMATERIALGETDATA(mesh->material)->data[1]);
"""
H1 = """static void MatFXSetEnvMapTexture(f32 envMtx[3][4], RwMatrix *objectMatrix, MatFXEffectData *env) {
    fn_80499C38(env->u.env.texture, 1);
    MatFXLoadEnvMapMatrix(envMtx, objectMatrix, env->u.env.frame, 0x21);
}

"""
H1b = """static void MatFXSetEnvMapTexture(f32 envMtx[3][4], RwMatrix *objectMatrix, MatFXMaterialData *env) {
    fn_80499C38(env->data[1].u.env.texture, 1);
    MatFXLoadEnvMapMatrix(envMtx, objectMatrix, env->data[1].u.env.frame, 0x21);
}

"""
B1_NEWb = """    if (envMap) {
        MatFXSetEnvMapTexture(envMtx, objectMatrix, MATFXMATERIALGETDATA(mesh->material));
"""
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
B2_NEW = """    if (envMap) {
        MatFXSetEnvMapStage(&MATFXMATERIALGETDATA(mesh->material)->data[1]);
"""
H2 = """static void MatFXSetEnvMapStage(MatFXEffectData *env) {
    GXColor color;
    if (env->u.env.coef < 1.0f) {
        color.a = (u8)(255.9f * env->u.env.coef);
    } else {
        color.a = 0xFF;
    }
    GXSetTevKColor(0, color);
    fn_80398804(2, 0xFF, 0xFF, 0xFF);
    GXSetTevKAlphaSel(2, 0x1C);
    GXSetTevColorIn(2, 0xF, 1, 2, 0);
    GXSetTevColorOp(2, 0, 0, 0, 1, 0);
    if (env->u.env.useFrameBufferAlpha) {
        GXSetTevAlphaIn(2, 7, 6, 0, 7);
    } else {
        GXSetTevAlphaIn(2, 6, 7, 7, 7);
    }
    GXSetTevAlphaOp(2, 0, 0, 0, 1, 0);
}

"""
ANCHOR = "/* Bump map, with the environment map added when `envMap` is set:"
REPL = {
    "h1": [(B1_OLD, B1_NEW), (ANCHOR, H1 + ANCHOR)],
    "h1b": [(B1_OLD, B1_NEWb), (ANCHOR, H1b + ANCHOR)],
    "h2": [(B2_OLD, B2_NEW), (ANCHOR, H2 + ANCHOR)],
    "h12": [(B1_OLD, B1_NEW), (B2_OLD, B2_NEW), (ANCHOR, H1 + H2 + ANCHOR)],
    "h1b2": [(B1_OLD, B1_NEWb), (B2_OLD, B2_NEW), (ANCHOR, H1b + H2 + ANCHOR)],
}
