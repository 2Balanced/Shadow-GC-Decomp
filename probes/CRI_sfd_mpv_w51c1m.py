SCORE = ["fn_803F3CF4"]
OLD = "static inline s32 SfdMpvChkPrm(SfdMpvPrm *prm) {"
FN = "s32 fn_803F3CF4(SfdMpvHn *hn, SfdMpvWork *w) {"
REPL = {
    "auto": [(OLD, "#pragma push\n#pragma auto_inline on\nstatic s32 SfdMpvChkPrm(SfdMpvPrm *prm) {"), (FN, FN.replace("{", "{") ), ("    return 0;\n}\n\ns32 fn_803F3CF4(", "    return 0;\n}\n\n#pragma pop\ns32 fn_803F3CF4(")],
    "auto2": [("#include <CRI/c6.h>\n", "#include <CRI/c6.h>\n#pragma auto_inline on\n"), (OLD, "static s32 SfdMpvChkPrm(SfdMpvPrm *prm) {")],
    "nodefer": [("#include <CRI/c6.h>\n", "#include <CRI/c6.h>\n#pragma defer_codegen off\n")],
    "inlv": [("#include <CRI/c6.h>\n", "#include <CRI/c6.h>\n#pragma inline_depth(1)\n")],
}
