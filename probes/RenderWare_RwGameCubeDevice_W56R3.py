"""Wave 56 (R3): fn_80493C84: the choice as an inline function's return value (multiple returns)."""
SCORE = ["fn_80493C84"]
T = "        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;\n"
FN = "void fn_80493C84(RwDlRenderMode *mode, RwInt32 format) {"
F1 = "static RwInt32 ChooseFormat(RwInt32 format) {\n    if (lbl_805F164C->gx.aa != 0) {\n        return 2;\n    }\n    return format;\n}\n\n"
F2 = "static RwInt32 ChooseFormat(RwInt32 format) {\n    RwInt32 r = format;\n    if (lbl_805F164C->gx.aa != 0) {\n        r = 2;\n    }\n    return r;\n}\n\n"
F3 = "static RwInt32 ChooseFormat(RwInt32 format) {\n    if (lbl_805F164C->gx.aa == 0) {\n        return format;\n    }\n    return 2;\n}\n\n"
REPL = {}
for k, f in (("f1", F1), ("f2", F2), ("f3", F3)):
    for inl in ("", "inline "):
        ff = f.replace("static ", "static " + inl)
        REPL[k + ("i" if inl else "s")] = [(FN, ff + FN), (T, "        used = ChooseFormat(format);\n")]
