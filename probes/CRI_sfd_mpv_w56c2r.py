SCORE = ["fn_803F42F4"]
N1 = "        n1 = (si.c1.len < 3) ? si.c1.len : 3;\n"
N2 = "        n2 = SfdMpvMin3(si.c2.len);\n"
N2T = "        n2 = (si.c2.len < 3) ? si.c2.len : 3;\n"
INL = "static inline s32 SfdMpvMin3(s32 n) {\n    return (n < 3) ? n : 3;\n}\n"
INL3 = "static inline s32 SfdMpvMin3(s32 n) {\n    if (n < 3) {\n        return n;\n    }\n    return 3;\n}\n"
LOOPD = "        p = tmp;\n        for (i = 0; i < lim; p++, i++) {\n"
REPL = {
 "r1": [(N2, "        n2 = (si.c2.len < 3) ? SfdMpvResult(si.c2.len) : 3;\n")],
 "r2": [(N2, "        n2 = SfdMpvResult((si.c2.len < 3) ? si.c2.len : 3);\n")],
 "r3": [(INL, INL3)],
 "r1b": [(N2, "        n2 = (si.c2.len < 3) ? SfdMpvResult(si.c2.len) : SfdMpvResult(3);\n")],
 "r6": [(N2, N2T), (N1, "        n1 = SfdMpvResult((si.c1.len < 3) ? si.c1.len : 3);\n")],
 "r7": [(N2, N2T), (N1, "        n1 = (si.c1.len < 3) ? SfdMpvResult(si.c1.len) : 3;\n")],
 "r8": [(N2, N2T), (INL, INL + "static inline void SfdMpvNop(void) {\n}\n"), (N1, N1 + "        SfdMpvNop();\n")],
}
