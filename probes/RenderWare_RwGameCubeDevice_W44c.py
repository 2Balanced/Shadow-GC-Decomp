"""Wave 44 (w5): fn_80493C84 round 3: the if spellings under scoped optimizer pragmas (alone and in pairs)."""
import itertools
SCORE = ["fn_80493C84"]
OLD = """        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;
"""
SIG = "void fn_80493C84(RwDlRenderMode *mode, RwInt32 format) {"
END = "/* Attaches the driver's raster and texture plugins. */"
P = {"cse": ("opt_common_subs", "off"), "licm": ("opt_loop_invariants", "off"), "life": ("opt_lifetimes", "off"),
     "prop": ("opt_propagation", "off"), "ptr": ("opt_pointer_analysis", "on"), "sr": ("opt_strength_reduction", "off"),
     "dead": ("opt_dead_assignments", "off"), "sched": ("scheduling", "off"), "peep": ("peephole", "off")}
SH = {
    "if": [(OLD, "        used = format;\n        if (lbl_805F164C->gx.aa != 0) used = 2;\n")],
    "ifd": [(OLD, "        if (lbl_805F164C->gx.aa != 0) used = 2;\n"), ("        RwInt32 used;\n", "        RwInt32 used = format;\n")],
    "glob": [(OLD, "        lbl_805F15E4 = format;\n        if (lbl_805F164C->gx.aa != 0) lbl_805F15E4 = 2;\n        used = lbl_805F15E4;\n")],
    "parm": [(OLD, "        used = format;\n        if (lbl_805F164C->gx.aa != 0) format = 2;\n"), ("        lbl_805F15E4 = used;\n        lbl_805F15E8 = used;\n", "        lbl_805F15E4 = format;\n        lbl_805F15E8 = format;\n"), ("        switch (format) {\n        case 0:\n        case 1:\n            sDlVideoModes[3].depth = 24;", "        switch (used) {\n        case 0:\n        case 1:\n            sDlVideoModes[3].depth = 24;")],
    "tern": [],
}
REPL = {}
keys = list(P)
combos = [()] + [(k,) for k in keys] + list(itertools.combinations(keys[:7], 2))
for sk, sv in SH.items():
    for c in combos:
        if sk == "tern" and not c:
            continue
        pre = "".join("#pragma %s %s\n" % P[k] for k in c)
        post = "".join("#pragma %s reset\n" % P[k][0] for k in c)
        REPL[sk + "_" + "+".join(c)] = sv + ([(SIG, pre + SIG), (END, post + END)] if c else [])
