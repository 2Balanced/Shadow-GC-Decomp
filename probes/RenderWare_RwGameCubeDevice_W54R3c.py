"""Wave 54 (R3): fn_80493C84, the copy and the format choice in one inline expansion."""
SCORE = ["fn_80493C84"]
FN = "void fn_80493C84(RwDlRenderMode *mode, RwInt32 format) {\n"
HEAD = "    if (mode != NULL) {\n        RwInt32 used;\n        sDlRenderMode = *mode;\n        lbl_805F164C = &sDlRenderMode;\n        lbl_805F15EC = 0x2A;\n"
OLD = "        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;\n        lbl_805F15E4 = used;\n        lbl_805F15E8 = used;\n"
AA = "lbl_805F164C->gx.aa"
def inl(body, params="const RwDlRenderMode *m, RwInt32 f"):
    return "static inline void DevSetMode(%s) {\n%s}\n\n" % (params, body)
CP = "    sDlRenderMode = *m;\n    lbl_805F164C = &sDlRenderMode;\n    lbl_805F15EC = 0x2A;\n"
IFB = "    used = f;\n    if (%s) used = 2;\n    lbl_805F15E4 = used;\n    lbl_805F15E8 = used;\n" % AA
IFB2 = "    used = f;\n    if (%s != 0) {\n        used = 2;\n    }\n    lbl_805F15E4 = used;\n    lbl_805F15E8 = used;\n" % AA
TER = "    used = (%s != 0) ? 2 : f;\n    lbl_805F15E4 = used;\n    lbl_805F15E8 = used;\n" % AA
CALL = "    if (mode != NULL) {\n        DevSetMode(mode, format);\n"
REPL = {}
for nm, b in (("if", IFB), ("if2", IFB2), ("ter", TER)):
    REPL["all_" + nm] = [(FN, inl("    RwInt32 used;\n" + CP + b) + FN), (HEAD, CALL), (OLD, "")]
    REPL["allLate_" + nm] = [(FN, inl(CP + "    {\n    RwInt32 used;\n" + b.replace("\n    ", "\n        ").replace("    used = f", "        used = f", 1) + "    }\n") + FN), (HEAD, CALL), (OLD, "")]
    REPL["sel_" + nm] = [(FN, inl("    RwInt32 used;\n" + b, "RwInt32 f") + FN), (OLD, "        DevSetMode(format);\n")]
    REPL["ret_" + nm] = [(FN, "static inline RwInt32 DevPick(const RwDlRenderMode *m, RwInt32 f) {\n    RwInt32 used;\n" + CP + b.split("    lbl_805F15E4")[0] + "    return used;\n}\n\n" + FN), (HEAD, "    if (mode != NULL) {\n        RwInt32 used;\n        used = DevPick(mode, format);\n"), (OLD, "        lbl_805F15E4 = used;\n        lbl_805F15E8 = used;\n")]
