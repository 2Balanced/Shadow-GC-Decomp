"""Wave 44 (w5): fn_80493C84 with tools/shapesearch.py: the format choice's spellings as slots
(searched with pragmas three deep)."""
OLD = """        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;
"""
SIG = "void fn_80493C84(RwDlRenderMode *mode, RwInt32 format) {"
def inl(body, call="        used = DlFrameFormat(lbl_805F164C->gx.aa, format);\n", sig="u8 aa, RwInt32 format"):
    return [(OLD, call), (SIG, "static inline RwInt32 DlFrameFormat(" + sig + ") {\n" + body + "}\n\n" + SIG)]
REPL = {
    "res": inl("    RwInt32 result = format;\n\n    if (aa != 0) result = 2;\n    return result;\n"),
    "par": inl("    if (aa != 0) format = 2;\n    return format;\n"),
    "res1": inl("    RwInt32 result = format;\n\n    if (lbl_805F164C->gx.aa != 0) result = 2;\n    return result;\n", "        used = DlFrameFormat(format);\n", "RwInt32 format"),
    "resm": inl("    RwInt32 result = format;\n\n    if (mode->gx.aa != 0) result = 2;\n    return result;\n", "        used = DlFrameFormat(lbl_805F164C, format);\n", "const RwDlRenderMode *mode, RwInt32 format"),
    "if": [(OLD, "        used = format;\n        if (lbl_805F164C->gx.aa != 0) used = 2;\n")],
    "void": [(OLD + "        lbl_805F15E4 = used;\n        lbl_805F15E8 = used;\n", "        DlSetFrameFormat(format);\n"),
             (SIG, "static inline void DlSetFrameFormat(RwInt32 format) {\n    RwInt32 used = format;\n\n    if (lbl_805F164C->gx.aa != 0) used = 2;\n    lbl_805F15E4 = used;\n    lbl_805F15E8 = used;\n}\n\n" + SIG)],
    "copyinl": [("        sDlRenderMode = *mode;\n        lbl_805F164C = &sDlRenderMode;\n", "        DlKeepMode(mode);\n"), (OLD, "        used = format;\n        if (lbl_805F164C->gx.aa != 0) used = 2;\n"),
                (SIG, "static inline void DlKeepMode(const RwDlRenderMode *mode) {\n    sDlRenderMode = *mode;\n    lbl_805F164C = &sDlRenderMode;\n}\n\n" + SIG)],
}
