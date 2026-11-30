"""Wave 44 (g6): fn_80038780 - where the alpha factors' pointer is made (retail has its addi in the
last block and still an lfsx), each place under every optimizer pragma (tools/shapesearch.py)."""
D = "    float *alpha = fade->m_alpha;\n"
R = "    color.red = color.red * fade->m_scaleRed + 0.5f;\n"
A = "    color.alpha = color.alpha * alpha[lbl_805F0170] + 0.5f;\n"
ALTS = {
    "decl": (D, ["", "    float *alpha;\n"]),
    "red": (R, [D + R, "    alpha = fade->m_alpha;\n" + R, "    float *alpha = fade->m_alpha;\n    s32 screen = lbl_805F0170;\n" + R]),
    "alpha": (A, ["    alpha = fade->m_alpha;\n" + A, D + A, "    color.alpha = color.alpha * fade->m_alpha[lbl_805F0170] + 0.5f;\n",
                  "    color.alpha = color.alpha * alpha[screen] + 0.5f;\n"]),
}
ALTS_MODE = "cross"
