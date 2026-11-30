"""Wave 44: InitScene with the weak first .rodata object in place (see Game/csdAccess.cpp)."""
SCORE = ["InitScene__Q24Chao3CSDFPQ34Chao3CSD11SSceneStatePCQ34Chao3CSD10SSceneInfoPv"]
S3 = """    s_matrixPool = (f32 *)state->m_matrices;
    s_matrixPoolSize = n;
    s_matrixPoolUsed = 0;
    InitLayers(state, info, texList);
    s_matrixPool = 0;
"""
C3 = """    SetMatrixPool((f32 *)state->m_matrices, n);
    InitLayers(state, info, texList);
    ResetMatrixPool();
"""
U = """        state->m_layers[i].m_updated = 0;
        castIndex += layers[i].m_castCount;
"""
U2 = """        castIndex += layers[i].m_castCount;
        state->m_layers[i].m_updated = 0;
"""
REPL = {
    "base": [],
    "calls": [(S3, C3)],
    "swap": [(U, U2)],
    "calls_swap": [(S3, C3), (U, U2)],
}

B = [(S3, C3), (U, U2)]
D0 = """    SLayerInfo *layers = info->m_layers;
    s32 castIndex = 0;
    state->m_layerCount = info->m_layerCount;
    state->m_layers = (SLayer *)(state + 1);
"""
N0 = """    s32 n = CountMatrices(state, info);
    if (n > 0) {
        state->m_matrices = fn_80360564(n * 0x18, "csdMotionPalette.cpp", 0xEA);
    }
"""
REPL.update({
    "d_cast_first": B + [(D0, "    s32 castIndex = 0;\n    SLayerInfo *layers = info->m_layers;\n    state->m_layerCount = info->m_layerCount;\n    state->m_layers = (SLayer *)(state + 1);\n")],
    "d_layers_late": B + [(D0, "    s32 castIndex = 0;\n    state->m_layerCount = info->m_layerCount;\n    state->m_layers = (SLayer *)(state + 1);\n    SLayerInfo *layers = info->m_layers;\n")],
    "d_layers_mid": B + [(D0, "    s32 castIndex = 0;\n    state->m_layerCount = info->m_layerCount;\n    SLayerInfo *layers = info->m_layers;\n    state->m_layers = (SLayer *)(state + 1);\n")],
    "d_const": B + [("    SLayerInfo *layers = info->m_layers;\n    s32 castIndex", "    const SLayerInfo *layers = info->m_layers;\n    s32 castIndex")],
    "d_constp": B + [("    SLayerInfo *layers = info->m_layers;\n    s32 castIndex", "    SLayerInfo *const layers = info->m_layers;\n    s32 castIndex")],
    "n_first": B + [(D0, "    s32 n;\n" + D0), ("    s32 n = CountMatrices", "    n = CountMatrices")],
    "n_first2": B + [(D0, "    s32 castIndex = 0;\n    s32 n;\n" + D0.replace("    s32 castIndex = 0;\n", "")), ("    s32 n = CountMatrices", "    n = CountMatrices")],
    "ij_outer": B + [(D0, D0 + "    s32 i;\n    s32 j;\n"), ("for (s32 i = 0; i < state->m_layerCount", "for (i = 0; i < state->m_layerCount"), ("for (s32 j = 0; j < state->m_layers[i].m_castCount", "for (j = 0; j < state->m_layers[i].m_castCount")],
    "set_inline_arg": B + [(C3, "    SetMatrixPool((f32 *)state->m_matrices, n);\n    InitLayers(state, info, texList);\n    s_matrixPool = 0;\n")],
})

H = "void InitScene(SSceneState *state, const SSceneInfo *info, void *texList) {\n"
T = "    ResetMatrixPool();\n}\n"
def pr(p, v="off"):
    return B + [(H, "#pragma %s %s\n" % (p, v) + H), (T, T + "#pragma %s reset\n" % p)]
for p in ["opt_common_subs", "opt_loop_invariants", "opt_lifetimes", "opt_propagation", "opt_dead_assignments", "opt_strength_reduction", "scheduling", "peephole"]:
    REPL["p_" + p] = pr(p)
REPL["p_pa_on"] = pr("opt_pointer_analysis", "on")
REPL.update({
    "layers_param": B + [("    SLayerInfo *layers = info->m_layers;\n    s32 castIndex", "    s32 castIndex"), ("layers[i].m_castCount", "info->m_layers[i].m_castCount")],
    "layers_3use": B + [("castIndex += layers[i].m_castCount;", "castIndex += (layers + i)->m_castCount;")],
    "reset_first": B + [(D0, D0), ("    state->m_updated = 0;\n    state->m_frame", "    ResetMatrixPool();\n    state->m_updated = 0;\n    state->m_frame")],
    "used_then_pool": [(U, U2), (S3, "    s_matrixPoolUsed = 0;\n    s_matrixPool = (f32 *)state->m_matrices;\n    s_matrixPoolSize = n;\n    InitLayers(state, info, texList);\n    s_matrixPool = 0;\n")],
    "size_first": [(U, U2), (S3, "    s_matrixPoolSize = n;\n    s_matrixPool = (f32 *)state->m_matrices;\n    s_matrixPoolUsed = 0;\n    InitLayers(state, info, texList);\n    s_matrixPool = 0;\n")],
})
