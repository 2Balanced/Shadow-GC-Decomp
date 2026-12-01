SCORE = ["fn_8040102C"]
A = "s32 fn_8040102C(SfhInfo *sh, s32 *out) {"
B = "    *out = SfhSwap32(data->f_C0);\n    return 1;\n}\n"
REPL = {"pp": [(A, "#pragma peephole off\n" + A), (B, B + "#pragma peephole reset\n")]}
