"""Wave 44: DrawLayer (3 rows: where the layer's casts are loaded) with the levers of this wave:
hoisted loads instead of named locals."""
SCORE = ["DrawLayer__Q24Chao3CSDFPvPCQ34Chao3CSD10SLayerInfoRCQ34Chao3CSD27RCPtr<Q34Chao3CSD8CTexList>PvPQ34Chao3CSD6SLayer"]
H = "void DrawLayer(void *scene, const SLayerInfo *info, const RCPtr<CTexList> &texList, void *unused, SLayer *layer) {\n"
B = """    s32 count;
    SCast *states;
    SCastInfo **casts;
    s32 i;
    casts = info->m_casts;
    states = layer->m_casts;
    count = info->m_castCount;
    for (i = 0; i < count; i++) {
        DrawCast(scene, casts[i], texList, unused, &states[i]);
    }
"""
def v(body, h=H):
    return [(H + B, h + body)]
REPL = {
    "base": [],
    "all_direct": v("    for (s32 i = 0; i < info->m_castCount; i++) {\n        DrawCast(scene, info->m_casts[i], texList, unused, &layer->m_casts[i]);\n    }\n"),
    "count_local": v("    s32 count = info->m_castCount;\n    for (s32 i = 0; i < count; i++) {\n        DrawCast(scene, info->m_casts[i], texList, unused, &layer->m_casts[i]);\n    }\n"),
    "const_layer": v(B, H.replace("SLayer *layer", "const SLayer *layer")),
    "const_layer_direct": v("    for (s32 i = 0; i < info->m_castCount; i++) {\n        DrawCast(scene, info->m_casts[i], texList, unused, &layer->m_casts[i]);\n    }\n", H.replace("SLayer *layer", "const SLayer *layer")),
    "const_layer_count": v("    s32 count = info->m_castCount;\n    for (s32 i = 0; i < count; i++) {\n        DrawCast(scene, info->m_casts[i], texList, unused, &layer->m_casts[i]);\n    }\n", H.replace("SLayer *layer", "const SLayer *layer")),
    "states_direct": v("    s32 count;\n    SCastInfo **casts;\n    s32 i;\n    casts = info->m_casts;\n    count = info->m_castCount;\n    for (i = 0; i < count; i++) {\n        DrawCast(scene, casts[i], texList, unused, &layer->m_casts[i]);\n    }\n", H.replace("SLayer *layer", "const SLayer *layer")),
    "casts_direct": v("    s32 count;\n    SCast *states;\n    s32 i;\n    states = layer->m_casts;\n    count = info->m_castCount;\n    for (i = 0; i < count; i++) {\n        DrawCast(scene, info->m_casts[i], texList, unused, &states[i]);\n    }\n"),
    "casts_direct_cl": v("    s32 count;\n    SCast *states;\n    s32 i;\n    states = layer->m_casts;\n    count = info->m_castCount;\n    for (i = 0; i < count; i++) {\n        DrawCast(scene, info->m_casts[i], texList, unused, &states[i]);\n    }\n", H.replace("SLayer *layer", "const SLayer *layer")),
}
