"""Wave 47 (r2): fn_80493C84 - `used` must be coloured before the copy's load temporaries (alloctrace)."""
SCORE = ["fn_80493C84"]
U = "        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;\n"
IF = "        used = format;\n        if (lbl_805F164C->gx.aa != 0) used = 2;\n"
SIG = "void fn_80493C84(RwDlRenderMode *mode, RwInt32 format) {"
REPL = {}
for pr in ("opt_lifetimes", "opt_propagation", "opt_common_subs", "opt_dead_assignments", "opt_loop_invariants"):
    REPL["if_" + pr] = [(U, IF), (SIG, "#pragma %s off\n" % pr + SIG)]
    REPL["t_" + pr] = [(SIG, "#pragma %s off\n" % pr + SIG)]
REPL["ptr"] = [(U, "        DlPick(&used, format);\n"), (SIG, "static inline void DlPick(RwInt32 *used, RwInt32 format) {\n    *used = format;\n    if (lbl_805F164C->gx.aa != 0) *used = 2;\n}\n\n" + SIG)]
REPL["ptr2"] = [(U, "        used = format;\n        DlPick(&used);\n"), (SIG, "static inline void DlPick(RwInt32 *used) {\n    if (lbl_805F164C->gx.aa != 0) *used = 2;\n}\n\n" + SIG)]
REPL["glob2"] = [(U + "        lbl_805F15E4 = used;\n        lbl_805F15E8 = used;\n", "        lbl_805F15E4 = format;\n        if (lbl_805F164C->gx.aa != 0) lbl_805F15E4 = 2;\n        lbl_805F15E8 = lbl_805F15E4;\n")]
