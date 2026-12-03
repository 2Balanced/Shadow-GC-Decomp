"""Wave 52 (agent G5): DrawSprite bodies (const cast; params pointer; wrap order)."""
import itertools
DS = "DrawSprite__Q24Chao3CSDFPvPCQ34Chao3CSD9SCastInfoRCQ34Chao3CSD27RCPtr<Q34Chao3CSD8CTexList>PQ34Chao3CSD5SCast"
DSC = DS.replace("PQ34Chao3CSD5SCast", "PCQ34Chao3CSD5SCast")
SCORE = [(DS, DSC)]
OLDH = "void DrawSprite(void *scene, const SCastInfo *info, const RCPtr<CTexList> &texList, SCast *cast) {\n"
NEWH = "void DrawSprite(void *scene, const SCastInfo *info, const RCPtr<CTexList> &texList, const SCast *cast) {\n"
SRC = open("src/Game/csdLoader.cpp", encoding="utf-8").read().replace("\r\n", "\n")
a = SRC.index(OLDH)
b = SRC.index("\n}\n", a) + 3
OLD = SRC[a:b]
WRAPS = {
 "st": "        s32 s = GetWrapS(info);\n        s32 t = GetWrapT(info);\n        GetRenderState()->SetWrap(t, s);\n",
 "ts": "        s32 t = GetWrapT(info);\n        s32 s = GetWrapS(info);\n        GetRenderState()->SetWrap(s, t);\n",
 "rl": "        GetRenderState()->SetWrap(GetWrapS(info), GetWrapT(info));\n",
 "rl2": "        GetRenderState()->SetWrap(GetWrapT(info), GetWrapS(info));\n",
}
FILT = {
 "loc": "        s32 filter = GetFilter(info);\n        GetRenderState()->SetFilter(filter);\n",
 "in": "        GetRenderState()->SetFilter(GetFilter(info));\n",
}
DECL = {
 "pt": "    const s32 *params = cast->m_params;\n    s32 *textures = cast->m_textures;\n",
 "tp": "    s32 *textures = cast->m_textures;\n    const s32 *params = cast->m_params;\n",
}
def body(d, f, w):
    return (NEWH + DECL[d] +
"""    if (textures != 0) {
        GetRenderState()->SetTexture(texList, *textures);
    }
    GetRenderState()->SetParams(cast->m_params);
    if (cast->m_textures != 0) {
""" + FILT[f] + WRAPS[w] + """    }
    switch (GetBlendMode(info)) {
    case 0:
        GetRenderState()->SetBlend(1);
        break;
    case 1:
        GetRenderState()->SetBlend(0);
        break;
    }
    s32 alpha;
    switch (GetAlphaMode(info)) {
    case 0:
    case 2:
        alpha = 1;
        break;
    case 1:
        alpha = 0;
        break;
    case 3:
        alpha = 0;
        break;
    default:
        alpha = 1;
        break;
    }
    GetRenderState()->SetAlpha(alpha);
    if (cast->m_textures != 0) {
        GetRenderState()->SetTextured(1);
        GetRenderState()->Apply();
        GetPlatform()->DrawTextured(cast->m_transformed, 4, params, 3);
    } else {
        GetRenderState()->SetTextured(0);
        GetRenderState()->Apply();
        GetPlatform()->Draw(cast->m_transformed, 4, params, 3);
    }
}
""")
REPL = {}
for d, f, w in itertools.product(DECL, FILT, WRAPS):
    REPL["%s_%s_%s" % (d, f, w)] = [(OLD, body(d, f, w))]
