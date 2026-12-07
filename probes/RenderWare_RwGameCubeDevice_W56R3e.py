"""Wave 56 (R3): fn_80493C84: the constant arm from a local set in an earlier block (before the mode test)."""
SCORE = ["fn_80493C84"]
T = "        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;\n"
FN = "void fn_80493C84(RwDlRenderMode *mode, RwInt32 format) {\n"
REPL = {
    "top": [(FN, FN + "    RwInt32 two = 2;\n"), (T, "        used = (lbl_805F164C->gx.aa != 0) ? two : format;\n")],
    "top_or": [(FN, FN + "    RwInt32 two = 2;\n"), (T, "        used = (lbl_805F164C->gx.aa != 0) ? (two | 0) : format;\n")],
    "top_if": [(FN, FN + "    RwInt32 two = 2;\n"), (T, "        used = format;\n        if (lbl_805F164C->gx.aa != 0) {\n            used = two;\n        }\n")],
    "top_shr": [(FN, FN + "    RwInt32 two = 2;\n"), (T, "        used = (lbl_805F164C->gx.aa != 0) ? two + ((RwUInt32)format >> 32) : format;\n")],
}
