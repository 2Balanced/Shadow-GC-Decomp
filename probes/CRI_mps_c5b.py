H = "static inline void mps_InitHn(MpsHn *hn, int n) {\n"
F = "int fn_803D4F90(int n, MpsWork *work) {\n"
REPL = {
    "a1": [(H, "#pragma auto_inline on\nstatic void mps_InitHn(MpsHn *hn, int n) {\n"), (F, F.replace("int fn", "int fn"))],
    "a2": [(H, "#pragma auto_inline on\nstatic void mps_InitHn(MpsHn *hn, int n) {\n"), (F, "#pragma auto_inline reset\n" + F)],
    "a3": [(H, "#pragma auto_inline on\nstatic void mps_InitHn(MpsHn *hn, int n) {\n"), ("    fn_803D4B20();\n    return 0;\n}\n", "    fn_803D4B20();\n    return 0;\n}\n#pragma auto_inline reset\n")],
    "a4": [(H, "static void mps_InitHn(MpsHn *hn, int n) {\n"), (F, "#pragma auto_inline on\n" + F), ("    fn_803D4B20();\n    return 0;\n}\n", "    fn_803D4B20();\n    return 0;\n}\n#pragma auto_inline reset\n")],
}
SCORE = ["fn_803D4F90"]
