"""Wave 43: fn_80038780 - the four scale lines in an inline function."""
SCORE = ["fn_80038780"]
F = 'extern "C" RpMaterial *fn_80038780(RpMaterial *material, void *data) {\n'
DECL = "    float *alpha = fade->m_alpha;\n"
LINES = """    color.red = color.red * fade->m_scaleRed + 0.5f;
    color.green = color.green * fade->m_scaleGreen + 0.5f;
    color.blue = color.blue * fade->m_scaleBlue + 0.5f;
    color.alpha = color.alpha * alpha[lbl_805F0170] + 0.5f;
"""
INL1 = """inline void ScaleColor_(RwRGBA &color, const UnkFade_80038198 *fade) {
    color.red = color.red * fade->m_scaleRed + 0.5f;
    color.green = color.green * fade->m_scaleGreen + 0.5f;
    color.blue = color.blue * fade->m_scaleBlue + 0.5f;
    color.alpha = color.alpha * fade->m_alpha[lbl_805F0170] + 0.5f;
}

"""
INL2 = INL1.replace("const UnkFade_80038198 *fade", "UnkFade_80038198 *fade")
INL3 = """inline void ScaleColor_(RwRGBA &color, UnkFade_80038198 *fade, float *alpha) {
    color.red = color.red * fade->m_scaleRed + 0.5f;
    color.green = color.green * fade->m_scaleGreen + 0.5f;
    color.blue = color.blue * fade->m_scaleBlue + 0.5f;
    color.alpha = color.alpha * alpha[lbl_805F0170] + 0.5f;
}

"""
INL4 = """inline u8 ScaleAlpha_(u8 value, float *alpha) {
    return value * alpha[lbl_805F0170] + 0.5f;
}

"""
REPL = {
    "base": [],
    "inl1": [(F, INL1 + F), (DECL, ""), (LINES, "    ScaleColor_(color, fade);\n")],
    "inl2": [(F, INL2 + F), (DECL, ""), (LINES, "    ScaleColor_(color, fade);\n")],
    "inl3": [(F, INL3 + F), (DECL, ""), (LINES, "    ScaleColor_(color, fade, fade->m_alpha);\n")],
    "inl3b": [(F, INL3 + F), (LINES, "    ScaleColor_(color, fade, alpha);\n")],
    "inl4": [(F, INL4 + F), (DECL, ""), (LINES, LINES.replace("    color.alpha = color.alpha * alpha[lbl_805F0170] + 0.5f;\n", "    color.alpha = ScaleAlpha_(color.alpha, fade->m_alpha);\n"))],
}
FD = "    UnkFade_80038198 *fade = (UnkFade_80038198 *)data;\n    if (fade == 0) {\n        return material;\n    }\n    fn_800389A4(material, 0);\n"
REPL["const_fade"] = [(FD, FD.replace("    UnkFade_80038198 *fade = (UnkFade_80038198 *)data;\n", "    const UnkFade_80038198 *fade = (const UnkFade_80038198 *)data;\n")), ("    float *alpha = fade->m_alpha;\n", "    const float *alpha = fade->m_alpha;\n")]
REPL["const_fade_noalpha"] = [(FD, FD.replace("    UnkFade_80038198 *fade = (UnkFade_80038198 *)data;\n", "    const UnkFade_80038198 *fade = (const UnkFade_80038198 *)data;\n")), ("    float *alpha = fade->m_alpha;\n", ""), ("alpha[lbl_805F0170]", "fade->m_alpha[lbl_805F0170]")]
REPL["const_alpha"] = [("    float *alpha = fade->m_alpha;\n", "    const float *alpha = fade->m_alpha;\n")]
