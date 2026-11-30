"""Wave 44: InitScene, the layer table's register (retail r31, above the statics' pooled base)."""
SCORE = ["InitScene__Q24Chao3CSDFPQ34Chao3CSD11SSceneStatePCQ34Chao3CSD10SSceneInfoPv"]
L = "    SLayerInfo *layers = info->m_layers;\n"
REPL = {
    "base": [],
    "no_local": [(L, ""), ("= layers[i].m_castCount;", "= info->m_layers[i].m_castCount;"), ("castIndex += layers[i].m_castCount;", "castIndex += info->m_layers[i].m_castCount;")],
    "no_local_first": [(L, ""), ("= layers[i].m_castCount;", "= info->m_layers[i].m_castCount;")],
}
