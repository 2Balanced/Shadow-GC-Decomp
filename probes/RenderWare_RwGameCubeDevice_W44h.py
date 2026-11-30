"""Wave 44 (w5): fn_80493C84 round 8: inline-function spellings of the format choice under scoped
optimizer pragmas, alone and in pairs (the lever that closed RpMatFX's fn_804A09D0)."""
import itertools
SCORE = ["fn_80493C84"]
OLD = """        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;
"""
SIG = "void fn_80493C84(RwDlRenderMode *mode, RwInt32 format) {"
END = "/* Attaches the driver's raster and texture plugins. */"
def inl(body, call="        used = DlFrameFormat(lbl_805F164C->gx.aa, format);\n", sig="u8 aa, RwInt32 format"):
    return [(OLD, call), (SIG, "static inline RwInt32 DlFrameFormat(" + sig + ") {\n" + body + "}\n\n" + SIG)]
SH = {
    "res": inl("    RwInt32 result = format;\n\n    if (aa != 0) result = 2;\n    return result;\n"),
    "par": inl("    if (aa != 0) format = 2;\n    return format;\n"),
    "res1": inl("    RwInt32 result = format;\n\n    if (lbl_805F164C->gx.aa != 0) result = 2;\n    return result;\n", "        used = DlFrameFormat(format);\n", "RwInt32 format"),
    "par1": inl("    if (lbl_805F164C->gx.aa != 0) format = 2;\n    return format;\n", "        used = DlFrameFormat(format);\n", "RwInt32 format"),
    "if": [(OLD, "        used = format;\n        if (lbl_805F164C->gx.aa != 0) used = 2;\n")],
    "blk": [(OLD, "        {\n            RwInt32 chosen = format;\n            if (lbl_805F164C->gx.aa != 0) chosen = 2;\n            used = chosen;\n        }\n")],
}
P = {"cse": ("opt_common_subs", "off"), "licm": ("opt_loop_invariants", "off"), "life": ("opt_lifetimes", "off"),
     "prop": ("opt_propagation", "off"), "ptr": ("opt_pointer_analysis", "on"), "sr": ("opt_strength_reduction", "off"),
     "dead": ("opt_dead_assignments", "off")}
REPL = {}
combos = [()] + [(k,) for k in P] + list(itertools.combinations(list(P), 2))
for sk, sv in SH.items():
    for c in combos:
        pre = "".join("#pragma %s %s\n" % P[k] for k in c)
        post = "".join("#pragma %s reset\n" % P[k][0] for k in c)
        REPL[sk + "_" + "+".join(c)] = sv + ([(SIG, pre + SIG), (END, post + END)] if c else [])
