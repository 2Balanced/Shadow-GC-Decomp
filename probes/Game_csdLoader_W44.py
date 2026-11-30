"""Wave 44: the weak first .rodata object (see Game/csdAccess.cpp) instead of '#pragma pool_data off'."""
SCORE = ["InterpolateHermite__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey",
         "Interpolate__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey",
         "DrawQuads__Q24Chao3CSDFPvPCQ34Chao3CSD9SCastInfoRCQ34Chao3CSD27RCPtr<Q34Chao3CSD8CTexList>PvPQ34Chao3CSD5SCast",
         "DrawSprite__Q24Chao3CSDFPvPCQ34Chao3CSD9SCastInfoRCQ34Chao3CSD27RCPtr<Q34Chao3CSD8CTexList>PQ34Chao3CSD5SCast",
         "DrawLayer__Q24Chao3CSDFPvPCQ34Chao3CSD10SLayerInfoRCQ34Chao3CSD27RCPtr<Q34Chao3CSD8CTexList>PvPQ34Chao3CSD6SLayer",
         "GetRenderState__Q24Chao3CSDFv", "LoadFile__Q24Chao3CSDFPPvPUlPPvPUlPCvUl", "RelocateFile__Q24Chao3CSDFPPvPv"]
W = "__declspec(weak) extern const s32 kCsdWeakRodataHead = 0;\n"
REPL = {
    "base": [],
    "weak": [("#pragma pool_data off\n\n#define FP_NAN", W + "\n#define FP_NAN"), ("#pragma pool_data on\nSRenderState", "SRenderState"), ("    return &s_state;\n}\n#pragma pool_data off\n", "    return &s_state;\n}\n")],
}
