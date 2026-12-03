SCORE = ["fn_803D1568"]
A = "/* Create. */\nSfxAHn *fn_803D1568(void) {"
P = "    hn->param0 = 0;\n    hn->param1 = 0x1F;\n    hn->param2 = 100;\n"
AL = "    hn->alpha0 = 0;\n    hn->alpha1 = 0x7F;\n    hn->alpha2 = 0xFF;\n"
SP = "static inline void sfxa_SetParam(SfxAHn *hn, int a, int b, int c) {\n    hn->param0 = a;\n    hn->param1 = b;\n    hn->param2 = c;\n}\n\n"
SA = "static inline void sfxa_SetAlpha(SfxAHn *hn, int a, int b, int c) {\n    hn->alpha0 = a;\n    hn->alpha1 = b;\n    hn->alpha2 = c;\n}\n\n"
SAu = SA.replace("int a, int b, int c", "unsigned char a, unsigned char b, unsigned char c")
CNT = "    sfxa_pool.count++;\n"
REPL = {
 "p": [(A, SP + A), (P, "    sfxa_SetParam(hn, 0, 0x1F, 100);\n")],
 "a": [(A, SA + A), (AL, "    sfxa_SetAlpha(hn, 0, 0x7F, 0xFF);\n")],
 "pa": [(A, SP + SA + A), (P, "    sfxa_SetParam(hn, 0, 0x1F, 100);\n"), (AL, "    sfxa_SetAlpha(hn, 0, 0x7F, 0xFF);\n")],
 "pau": [(A, SP + SAu + A), (P, "    sfxa_SetParam(hn, 0, 0x1F, 100);\n"), (AL, "    sfxa_SetAlpha(hn, 0, 0x7F, 0xFF);\n")],
 "au": [(A, SAu + A), (AL, "    sfxa_SetAlpha(hn, 0, 0x7F, 0xFF);\n")],
 "cnt1": [(CNT, "    sfxa_pool.count += 1;\n")],
 "cnt2": [(CNT, "    sfxa_pool.count = sfxa_pool.count + 1;\n")],
 "cntp": [(CNT, "    {\n        SfxAPool *pool = &sfxa_pool;\n        pool->count++;\n    }\n")],
 "all": [(A, SP + SA + "static inline void sfxa_Init(SfxAHn *hn) {\n    sfxa_SetParam(hn, 0, 0x1F, 100);\n    hn->busy = 1;\n    sfxa_SetAlpha(hn, 0, 0x7F, 0xFF);\n}\n\n" + A), (P + "    hn->busy = 1;\n" + AL, "    sfxa_Init(hn);\n")],
}
