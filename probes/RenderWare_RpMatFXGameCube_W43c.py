"""Wave 43 (w5): fn_804A3DB0 (bump map): the first block written like the second."""
SCORE = ["fn_804A3DB0"]
B1_OLD = """    if (envMap) {
        MatFXSetEnvMapTexture(envMtx, objectMatrix, &MATFXMATERIALGETDATA(mesh->material)->data[1]);
"""
H1 = """static void MatFXSetEnvMapTexture(f32 envMtx[3][4], RwMatrix *objectMatrix, MatFXEffectData *env) {
    fn_80499C38(env->u.env.texture, 1);
    MatFXLoadEnvMapMatrix(envMtx, objectMatrix, env->u.env.frame, 0x21);
}

"""
REPL = {
    "same": [(H1, ""), (B1_OLD, """    if (envMap) {
        MatFXEnvMapData *env = &MATFXMATERIALGETDATA(mesh->material)->data[1].u.env;
        fn_80499C38(env->texture, 1);
        MatFXLoadEnvMapMatrix(envMtx, objectMatrix, env->frame, 0x21);
""")],
}
