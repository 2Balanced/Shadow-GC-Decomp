"""Wave 44 (w5): fn_80493C84 round 2: conditions the front end does not turn round."""
SCORE = ["fn_80493C84"]
OLD = """        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;
"""
def v(s):
    return [(OLD, s)]
REPL = {
    "lt1": v("        used = (lbl_805F164C->gx.aa < 1) ? format : 2;\n"),
    "le0": v("        used = (lbl_805F164C->gx.aa <= 0) ? format : 2;\n"),
    "ge1": v("        used = (lbl_805F164C->gx.aa >= 1) ? 2 : format;\n"),
    "gt0": v("        used = (lbl_805F164C->gx.aa > 0) ? 2 : format;\n"),
    "gt0b": v("        used = !(lbl_805F164C->gx.aa > 0) ? format : 2;\n"),
    "false": v("        used = (lbl_805F164C->gx.aa == FALSE) ? format : 2;\n"),
    "ne1": v("        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;\n".replace("? 2 : format", "== 0 ? format : 2")),
    "ifret": [(OLD, "        used = DlFrameFormat(lbl_805F164C->gx.aa, format);\n"),
              ("void fn_80493C84(RwDlRenderMode *mode, RwInt32 format) {", "static inline RwInt32 DlFrameFormat(RwBool aa, RwInt32 format) {\n    return aa ? 2 : format;\n}\n\nvoid fn_80493C84(RwDlRenderMode *mode, RwInt32 format) {")],
    "ifret2": [(OLD, "        used = DlFrameFormat(lbl_805F164C->gx.aa, format);\n"),
              ("void fn_80493C84(RwDlRenderMode *mode, RwInt32 format) {", "static inline RwInt32 DlFrameFormat(RwBool aa, RwInt32 format) {\n    if (aa) return 2;\n    return format;\n}\n\nvoid fn_80493C84(RwDlRenderMode *mode, RwInt32 format) {")],
    "ifret3": [(OLD, "        used = DlFrameFormat(lbl_805F164C->gx.aa, format);\n"),
              ("void fn_80493C84(RwDlRenderMode *mode, RwInt32 format) {", "static inline RwInt32 DlFrameFormat(RwBool aa, RwInt32 format) {\n    if (!aa) return format;\n    return 2;\n}\n\nvoid fn_80493C84(RwDlRenderMode *mode, RwInt32 format) {")],
    "ifret4": [(OLD, "        used = DlFrameFormat(lbl_805F164C->gx.aa, format);\n"),
              ("void fn_80493C84(RwDlRenderMode *mode, RwInt32 format) {", "static inline RwInt32 DlFrameFormat(u8 aa, RwInt32 format) {\n    RwInt32 result = format;\n    if (aa) result = 2;\n    return result;\n}\n\nvoid fn_80493C84(RwDlRenderMode *mode, RwInt32 format) {")],
    "macro": v("        used = format;\n        if (lbl_805F164C->gx.aa != 0) {\n            used = 2;\n        }\n        used = used;\n"),
    "volat": [(OLD, "        used = format;\n        if (lbl_805F164C->gx.aa != 0) used = 2;\n"), ("        RwInt32 used;\n", "        register RwInt32 used;\n")],
}
