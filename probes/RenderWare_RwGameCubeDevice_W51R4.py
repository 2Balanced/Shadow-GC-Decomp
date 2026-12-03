"""Wave 51 (R4): fn_80493C84 - `used` as a later web of a variable that held an earlier value
(wave 47: a copy into a variable's second web is coalesced, and split webs are numbered between
the declared locals and the back end's temporaries)."""
SCORE = ["fn_80493C84"]
U = "        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;\n"
IF = "        used = format;\n        if (lbl_805F164C->gx.aa != 0) used = 2;\n"
C = "        lbl_805F15EC = 0x2A;\n"
D = "        RwInt32 used;\n"
REPL = {
    "w2a_if": [(C, "        used = 0x2A;\n        lbl_805F15EC = used;\n"), (U, IF)],
    "w2a_tern": [(C, "        used = 0x2A;\n        lbl_805F15EC = used;\n")],
    "wfmt_if": [(C, C + "        used = format;\n        lbl_805F15E4 = used;\n"), (U, "        if (lbl_805F164C->gx.aa != 0) used = 2;\n")],
    "fmtvar_if": [(D, "        RwInt32 used = 0x2A;\n"), (C, "        lbl_805F15EC = used;\n"), (U, IF)],
}
for k in list(REPL):
    REPL[k + "_cs"] = REPL[k] + [("void fn_80493C84(RwDlRenderMode *mode, RwInt32 format) {", "#pragma opt_common_subs off\nvoid fn_80493C84(RwDlRenderMode *mode, RwInt32 format) {")]
