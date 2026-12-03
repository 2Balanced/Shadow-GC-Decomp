"""Wave 52 (agent G5): DrawLayer's layer read through a pointer to const (no memory edge to the stmw)."""
DL = "DrawLayer__Q24Chao3CSDFPvPCQ34Chao3CSD10SLayerInfoRCQ34Chao3CSD27RCPtr<Q34Chao3CSD8CTexList>PvPQ34Chao3CSD6SLayer"
SCORE = [DL]
OLD = "    states = layer->m_casts;\n"
REPL = {
    "base": [],
    "cast": [(OLD, "    states = ((const SLayer *)layer)->m_casts;\n")],
    "local": [("    s32 i;\n    casts = info->m_casts;\n", "    s32 i;\n    const SLayer *l = layer;\n    casts = info->m_casts;\n"), (OLD, "    states = l->m_casts;\n")],
}
REPL["localprop"] = REPL["local"] + [("#pragma dont_inline on\nvoid DrawLayer(", "#pragma dont_inline on\n#pragma opt_propagation off\nvoid DrawLayer(")]
REPL["ref"] = [(OLD, "    states = static_cast<const SLayer &>(*layer).m_casts;\n")]
REPL["volatilecast"] = [(OLD, "    states = *(SCast *const *)&layer->m_casts;\n")]
DLC = "DrawLayer__Q24Chao3CSDFPvPCQ34Chao3CSD10SLayerInfoRCQ34Chao3CSD27RCPtr<Q34Chao3CSD8CTexList>PvPCQ34Chao3CSD6SLayer"
REPL["constparam"] = [("const RCPtr<CTexList> &texList, void *unused, SLayer *layer) {\n    s32 count;\n    SCast *states;\n    SCastInfo **casts;", "const RCPtr<CTexList> &texList, void *unused, const SLayer *layer) {\n    s32 count;\n    SCast *states;\n    SCastInfo **casts;")]
XI = "static inline SCast *LayerCasts(const SLayer *l) { return l->m_casts; }\n"
REPL["inline"] = [("#pragma dont_inline on\nvoid DrawLayer(", XI + "#pragma dont_inline on\nvoid DrawLayer("), (OLD, "    states = LayerCasts(layer);\n")]
XI2 = "struct SLayerView { static SCast *Casts(const SLayer *l) { return l->m_casts; } };\n"
REPL["inline2"] = [("#pragma dont_inline on\nvoid DrawLayer(", XI2 + "#pragma dont_inline on\nvoid DrawLayer("), (OLD, "    states = SLayerView::Casts(layer);\n")]
END = "        DrawCast(scene, casts[i], texList, unused, &states[i]);\n    }\n}\n#pragma dont_inline reset\n"
END2 = "        DrawCast(scene, casts[i], texList, unused, &states[i]);\n    }\n}\n#pragma auto_inline reset\n"
REPL["auto"] = [("#pragma dont_inline on\nvoid DrawLayer(", XI + "#pragma auto_inline off\nvoid DrawLayer("), (OLD, "    states = LayerCasts(layer);\n"), (END, END2)]
REPL["pa"] = [("#pragma dont_inline on\nvoid DrawLayer(", "#pragma opt_pointer_analysis on\n#pragma dont_inline on\nvoid DrawLayer("), (END, END + "#pragma opt_pointer_analysis reset\n")]
REPL["pacast"] = REPL["pa"] + REPL["cast"]
