"""Wave 53 (R3): fn_80493C84, the frame buffer format: if forms for autowant."""
SCORE = ["fn_80493C84"]
OLD = "        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;\n"
REPL = {
    "if": [(OLD, "        used = format;\n        if (lbl_805F164C->gx.aa != 0) {\n            used = 2;\n        }\n")],
    "iftop": [(OLD, "        if (lbl_805F164C->gx.aa != 0) {\n            used = 2;\n        }\n"),
              ("        RwInt32 used;\n        sDlRenderMode = *mode;\n", "        RwInt32 used;\n        used = format;\n        sDlRenderMode = *mode;\n")],
}
FN = "void fn_80493C84(RwDlRenderMode *mode, RwInt32 format) {"
INL = {
 "il": "static inline RwInt32 DlFormat(RwInt32 format) {\n    RwInt32 used = format;\n\n    if (lbl_805F164C->gx.aa != 0) {\n        used = 2;\n    }\n    return used;\n}\n\n",
 "ip": "static inline RwInt32 DlFormat(RwInt32 format) {\n    if (lbl_805F164C->gx.aa != 0) {\n        format = 2;\n    }\n    return format;\n}\n\n",
}
for k, s in INL.items():
    REPL[k] = [(FN, s + FN), (OLD, "        used = DlFormat(format);\n")]
    REPL[k + "_d"] = [(FN, s + FN), (OLD, ""), ("        lbl_805F15E4 = used;\n        lbl_805F15E8 = used;\n", "        lbl_805F15E4 = lbl_805F15E8 = DlFormat(format);\n")]
