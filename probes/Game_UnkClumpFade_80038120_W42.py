"""Wave 42: fn_80038780 (retail computes fade + 0x10 first and loads the alpha factor with lfsx):
the alpha factors through a pointer of their own."""
SCORE = ["fn_80038780"]
A = "    color.alpha = color.alpha * fade->m_alpha[lbl_805F0170] + 0.5f;\n"
TOP = "    fn_800389A4(material, 0);\n    RwRGBA color = material->color;\n"
SC = "    color.red = color.red * fade->m_scaleRed + 0.5f;\n"
REPL = {
    "ptr_before_scale": [(SC, "    float *alpha = fade->m_alpha;\n" + SC), (A, "    color.alpha = color.alpha * alpha[lbl_805F0170] + 0.5f;\n")],
    "ptr_top": [(TOP, TOP + "    float *alpha = fade->m_alpha;\n"), (A, "    color.alpha = color.alpha * alpha[lbl_805F0170] + 0.5f;\n")],
    "ptr_top_const": [(TOP, TOP + "    const float *alpha = fade->m_alpha;\n"), (A, "    color.alpha = color.alpha * alpha[lbl_805F0170] + 0.5f;\n")],
    "ptr_first": [("    UnkFade_80038198 *fade = (UnkFade_80038198 *)data;\n", "    UnkFade_80038198 *fade = (UnkFade_80038198 *)data;\n    float *alpha = fade->m_alpha;\n"),
                  (A, "    color.alpha = color.alpha * alpha[lbl_805F0170] + 0.5f;\n")],
    "expr_ptr": [(A, "    color.alpha = color.alpha * (fade->m_alpha)[lbl_805F0170] + 0.5f;\n")],
    "expr_ptr_add": [(A, "    color.alpha = color.alpha * *(fade->m_alpha + lbl_805F0170) + 0.5f;\n")],
    "idx_local": [(A, "    int index = lbl_805F0170;\n    color.alpha = color.alpha * fade->m_alpha[index] + 0.5f;\n")],
    "ptr_before_alpha": [(A, "    float *alpha = fade->m_alpha;\n    color.alpha = color.alpha * alpha[lbl_805F0170] + 0.5f;\n")],
}
IF1 = "    if (fade->m_color[0] >= 0.0f) {\n"
IF2 = "    if (fade->m_color[1] >= 0.0f) {\n"
IF3 = "    if (fade->m_color[2] >= 0.0f) {\n"
IF4 = "    if (fade->m_color[3] >= 0.0f) {\n"
AP = (A, "    color.alpha = color.alpha * alpha[lbl_805F0170] + 0.5f;\n")
for k, anchor in (("if1", IF1), ("if2", IF2), ("if3", IF3), ("if4", IF4)):
    for c in ("", "const "):
        REPL["ptr_" + k + ("_c" if c else "")] = [(anchor, "    " + c + "float *alpha = fade->m_alpha;\n" + anchor), AP]
REPL["ptr_top_constptr"] = [(TOP, TOP + "    float *const alpha = fade->m_alpha;\n"), AP]
REPL["ptr_mid_top"] = [(TOP, "    fn_800389A4(material, 0);\n    float *alpha = fade->m_alpha;\n    RwRGBA color = material->color;\n"), AP]
REPL["ptr_before_call"] = [(TOP, "    float *alpha = fade->m_alpha;\n" + TOP), AP]
ST = "struct UnkFade_80038198 {\n"
GET1 = "inline float *FadeAlphas_(UnkFade_80038198 *f) {\n    return f->m_alpha;\n}\n\n"
GET2 = "inline float FadeAlpha_(UnkFade_80038198 *f, int i) {\n    return f->m_alpha[i];\n}\n\n"
FN = "/* Applies a fade's colour to a material. */\n"
REPL["g_alphas"] = [(FN, GET1 + FN), (A, "    color.alpha = color.alpha * FadeAlphas_(fade)[lbl_805F0170] + 0.5f;\n")]
REPL["g_alpha"] = [(FN, GET2 + FN), (A, "    color.alpha = color.alpha * FadeAlpha_(fade, lbl_805F0170) + 0.5f;\n")]
REPL["g_alphas_local"] = [(FN, GET1 + FN), (A, "    float *alpha = FadeAlphas_(fade);\n    color.alpha = color.alpha * alpha[lbl_805F0170] + 0.5f;\n")]
REPL["g_alphas_scale"] = [(FN, GET1 + FN), (SC, "    float *alpha = FadeAlphas_(fade);\n" + SC), AP]
REPL["g_alphas_top"] = [(FN, GET1 + FN), (TOP, TOP + "    float *alpha = FadeAlphas_(fade);\n"), AP]
