"""Wave 44 (w5): fn_80493C84 round 6: optimization level and size/speed pragmas around the function."""
SCORE = ["fn_80493C84"]
OLD = """        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;
"""
SIG = "void fn_80493C84(RwDlRenderMode *mode, RwInt32 format) {"
END = "/* Attaches the driver's raster and texture plugins. */"
SH = {"tern": [], "terneq": [(OLD, "        used = (lbl_805F164C->gx.aa == 0) ? format : 2;\n")],
      "if": [(OLD, "        used = format;\n        if (lbl_805F164C->gx.aa != 0) used = 2;\n")],
      "ifelse": [(OLD, "        if (lbl_805F164C->gx.aa != 0) used = 2;\n        else used = format;\n")],
      "ifelse2": [(OLD, "        if (lbl_805F164C->gx.aa == 0) used = format;\n        else used = 2;\n")]}
PR = {"O3": ("#pragma optimization_level 3\n", "#pragma optimization_level reset\n"),
      "O2": ("#pragma optimization_level 2\n", "#pragma optimization_level reset\n"),
      "O1": ("#pragma optimization_level 1\n", "#pragma optimization_level reset\n"),
      "size": ("#pragma optimize_for_size on\n", "#pragma optimize_for_size reset\n"),
      "deadcode": ("#pragma opt_dead_code off\n", "#pragma opt_dead_code reset\n"),
      "glob": ("#pragma global_optimizer off\n", "#pragma global_optimizer reset\n"),
      "unroll": ("#pragma opt_unroll_loops off\n", "#pragma opt_unroll_loops reset\n"),
      "sched": ("#pragma scheduling off\n", "#pragma scheduling reset\n"),
      "peep": ("#pragma peephole off\n", "#pragma peephole reset\n"),
      "none": ("", "")}
REPL = {}
for sk, sv in SH.items():
    for pk, (a, b) in PR.items():
        if sk == "tern" and pk == "none":
            continue
        REPL[sk + "_" + pk] = sv + ([(SIG, a + SIG), (END, b + END)] if a else [])
