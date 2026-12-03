"""Wave 52 (agent G5): DrawSprite (wrap arguments evaluated right to left, params pointer kept)."""
DS = "DrawSprite__Q24Chao3CSDFPvPCQ34Chao3CSD9SCastInfoRCQ34Chao3CSD27RCPtr<Q34Chao3CSD8CTexList>PQ34Chao3CSD5SCast"
SCORE = [DS]
H = "void DrawSprite(void *scene, const SCastInfo *info, const RCPtr<CTexList> &texList, SCast *cast) {\n    s32 *textures = cast->m_textures;\n"
W = "        s32 s = GetWrapS(info);\n        s32 t = GetWrapT(info);\n        GetRenderState()->SetWrap(t, s);\n    }\n    switch (GetBlendMode(info)) {\n    case 0:\n        GetRenderState()->SetBlend(1);\n        break;\n    case 1:\n        GetRenderState()->SetBlend(0);\n        break;\n    }\n    s32 alpha;"
WR = "        GetRenderState()->SetWrap(GetWrapS(info), GetWrapT(info));\n    }\n    switch (GetBlendMode(info)) {\n    case 0:\n        GetRenderState()->SetBlend(1);\n        break;\n    case 1:\n        GetRenderState()->SetBlend(0);\n        break;\n    }\n    s32 alpha;"
WR2 = "        s32 t = GetWrapT(info);\n        s32 s = GetWrapS(info);\n        GetRenderState()->SetWrap(s, t);\n    }\n    switch (GetBlendMode(info)) {\n    case 0:\n        GetRenderState()->SetBlend(1);\n        break;\n    case 1:\n        GetRenderState()->SetBlend(0);\n        break;\n    }\n    s32 alpha;"
P1 = "    GetRenderState()->SetParams(cast->m_params);\n    if (cast->m_textures != 0) {\n        s32 filter = GetFilter(info);"
REPL = {"base": [], "wr": [(W, WR)], "wr2": [(W, WR2)]}
for k in ("wr", "wr2"):
    REPL[k + "_pa"] = REPL[k] + [(H, H + "    s32 *params = cast->m_params;\n"), (P1, P1.replace("cast->m_params", "params"))]
    REPL[k + "_pb"] = REPL[k] + [(H, H.replace("    s32 *textures", "    s32 *params = cast->m_params;\n    s32 *textures")), (P1, P1.replace("cast->m_params", "params"))]
D1 = "        GetPlatform()->DrawTextured(cast->m_transformed, 4, cast->m_params, 3);\n"
D2 = "        GetPlatform()->Draw(cast->m_transformed, 4, cast->m_params, 3);\n"
PL = [(D1, D1.replace("cast->m_params", "params")), (D2, D2.replace("cast->m_params", "params"))]
for k in ("wr", "wr2", "base"):
    REPL[k + "_pc"] = REPL[k] + [(H, H + "    s32 *params = cast->m_params;\n")] + PL
    REPL[k + "_pd"] = REPL[k] + [(H, H.replace("    s32 *textures", "    s32 *params = cast->m_params;\n    s32 *textures"))] + PL
    REPL[k + "_pe"] = REPL[k] + [(H, H.replace("    s32 *textures = cast->m_textures;\n", "    s32 *textures;\n    s32 *params;\n    textures = cast->m_textures;\n    params = cast->m_params;\n"))] + PL
