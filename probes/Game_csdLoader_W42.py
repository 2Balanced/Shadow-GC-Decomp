"""Wave 42: SwapEndian with the swaps written in C (the lever of Game/TExpandBG.cpp's helpers):
GC/2.7 recognises the shift-and-mask forms as lhz/sthbrx and lwz/stwbrx with the value in a free
argument register, where the __sthbrx/__stwbrx intrinsics use r0."""
SCORE = ["SwapEndian__Q24Chao3CSDFPvl"]
OLD2 = "        __sthbrx(*(u16 *)p, p, 0);\n"
OLD4 = "        __stwbrx(*(u32 *)p, p, 0);\n"
N2 = "        *(u16 *)p = ((*(u16 *)p >> 8) & 0xFF) | ((*(u16 *)p << 8) & 0xFF00);\n"
N4 = "        *(u32 *)p = (*(u32 *)p >> 24) | ((*(u32 *)p >> 8) & 0xFF00) | ((*(u32 *)p << 8) & 0xFF0000) | (*(u32 *)p << 24);\n"
N2b = "        {\n            u16 *h = (u16 *)p;\n            *h = ((*h >> 8) & 0xFF) | ((*h << 8) & 0xFF00);\n        }\n"
N4b = "        {\n            u32 *w = (u32 *)p;\n            *w = (*w >> 24) | ((*w >> 8) & 0xFF00) | ((*w << 8) & 0xFF0000) | (*w << 24);\n        }\n"
REPL = {
  "c_swap": [(OLD2, N2), (OLD4, N4)],
  "c_swap_ptr": [(OLD2, N2b), (OLD4, N4b)],
}
DL = """    casts = info->m_casts;
    states = layer->m_casts;
    count = info->m_castCount;
"""
DLS = "DrawLayer__Q24Chao3CSDFPvPCQ34Chao3CSD10SLayerInfoRCQ34Chao3CSD27RCPtr<Q34Chao3CSD8CTexList>PvPQ34Chao3CSD6SLayer"
REPL.update({
  "dl_states_first": [(DL, "    states = layer->m_casts;\n    casts = info->m_casts;\n    count = info->m_castCount;\n")],
  "dl_count_first": [(DL, "    count = info->m_castCount;\n    casts = info->m_casts;\n    states = layer->m_casts;\n")],
  "dl_csc": [(DL, "    casts = info->m_casts;\n    count = info->m_castCount;\n    states = layer->m_casts;\n")],
  "dl_direct": [(DL, "    casts = info->m_casts;\n    count = info->m_castCount;\n"), ("        DrawCast(scene, casts[i], texList, unused, &states[i]);\n", "        DrawCast(scene, casts[i], texList, unused, &layer->m_casts[i]);\n")],
})
SCORE = ["SwapEndian__Q24Chao3CSDFPvl", DLS]
DLF = "void DrawLayer(void *scene, const SLayerInfo *info, const RCPtr<CTexList> &texList, void *unused, SLayer *layer) {"
DLE = "#pragma dont_inline reset\n\n\nvoid DrawScene("
for p in ["opt_loop_invariants off", "opt_propagation off", "opt_strength_reduction off", "opt_lifetimes off", "opt_common_subs off", "opt_dead_assignments off"]:
    REPL["dlp_" + p.split()[0]] = [(DLF, "#pragma " + p + "\n" + DLF), (DLE, "#pragma " + p.split()[0] + " reset\n" + DLE)]
