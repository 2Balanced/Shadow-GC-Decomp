"""Wave 43: fn_80038780 (retail forms fade + 0x10 in the last block, fourth, and keeps red in r3)."""
SCORE = ["fn_80038780"]
DECL = "    float *alpha = fade->m_alpha;\n"
LAST = "    color.alpha = color.alpha * alpha[lbl_805F0170] + 0.5f;\n"
REPL = {
    "base": [],
    "const_last": [(DECL, ""), (LAST, "    float *const alpha = fade->m_alpha;\n" + LAST)],
    "const_last_block": [(DECL, ""), (LAST, "    {\n        float *const alpha = fade->m_alpha;\n    " + LAST + "    }\n")],
    "const_first": [(DECL, "    float *const alpha = fade->m_alpha;\n")],
    "cast_last": [(DECL, ""), (LAST, "    float *alpha = (float *)((u8 *)fade + 0x10);\n" + LAST)],
    "idx_last": [(DECL, ""), (LAST, "    float *alpha = fade->m_alpha;\n    s32 index = lbl_805F0170;\n    color.alpha = color.alpha * alpha[index] + 0.5f;\n")],
    "idx_first": [(LAST, "    s32 index = lbl_805F0170;\n    color.alpha = color.alpha * alpha[index] + 0.5f;\n")],
    "ptr_first_idx": [(DECL, ""), (LAST, "    color.alpha = color.alpha * *(fade->m_alpha + lbl_805F0170) + 0.5f;\n")],
}
F = 'extern "C" RpMaterial *fn_80038780(RpMaterial *material, void *data) {\n'
INL = "inline u8 ScaleByIndex_(u8 value, const float *factors, s32 index) {\n    return value * factors[index] + 0.5f;\n}\n\n"
INL2 = "inline u8 ScaleByIndex_(u8 value, float *factors, s32 index) {\n    return value * factors[index] + 0.5f;\n}\n\n"
INL3 = "inline float AlphaFactor_(float *factors, s32 index) {\n    return factors[index];\n}\n\n"
REPL["inl_param"] = [(F, INL + F), (DECL, ""), (LAST, "    color.alpha = ScaleByIndex_(color.alpha, fade->m_alpha, lbl_805F0170);\n")]
REPL["inl_param2"] = [(F, INL2 + F), (DECL, ""), (LAST, "    color.alpha = ScaleByIndex_(color.alpha, fade->m_alpha, lbl_805F0170);\n")]
REPL["inl_param3"] = [(F, INL3 + F), (DECL, ""), (LAST, "    color.alpha = color.alpha * AlphaFactor_(fade->m_alpha, lbl_805F0170) + 0.5f;\n")]
