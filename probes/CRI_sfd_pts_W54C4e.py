SCORE = ["fn_803FBE08"]
CALL = "TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);"
H = "static inline void TimeInfoUpdate(SfdHn *hn, SfdTimeInfo *ti, s32 *cfg) {\n    s32 chg;\n    s32 base;\n    s32 v;\n    s32 t;\n\n"
CF = "cfg[1] == -3"
A = "static inline void TimeInfoUpdate("
REPL = {"base": []}
G = "static inline s32 *PtsCfgP(u8 *b) {\n    s32 *c;\n    c = (s32 *)(b += 0x3554);\n    return c;\n}\n\n"
G2 = "static inline s32 *PtsCfgP(u8 *b) {\n    return (s32 *)(b += 0x3554);\n}\n\n"
G3 = "static inline s32 *PtsCfgP(s32 *b) {\n    s32 *c;\n    c = b += 0x3554 / 4;\n    return c;\n}\n\n"
for n, g, arg in [("g1", G, "(u8 *)hn"), ("g2", G2, "(u8 *)hn"), ("g3", G3, "(s32 *)hn")]:
    REPL[n] = [(A, g + A), (CALL, "TimeInfoUpdate(hn, hn->tinfo, PtsCfgP(%s));" % arg)]
# moved param inside TimeInfoUpdate
H2 = H.replace("s32 *cfg) {", "u8 *b) {").replace("    s32 t;\n", "    s32 t;\n    s32 *cfg;\n")
REPL["m1"] = [(H, H2 + "    cfg = (s32 *)(b += 0x3554);\n"), (CALL, "TimeInfoUpdate(hn, hn->tinfo, (u8 *)hn);")]
REPL["m2"] = [(H, H2), ("    if (fn_803F0864(hn) != 0) {\n        return;\n    }\n    chg = 0;\n", "    cfg = (s32 *)(b += 0x3554);\n    if (fn_803F0864(hn) != 0) {\n        return;\n    }\n    chg = 0;\n"), (CALL, "TimeInfoUpdate(hn, hn->tinfo, (u8 *)hn);")]
REPL["m3"] = [(H, H2.replace("    s32 *cfg;\n", "") ), (CF, "((s32 *)(b += 0x3554))[1] == -3"), (CALL, "TimeInfoUpdate(hn, hn->tinfo, (u8 *)hn);")]
H3 = H.replace("s32 *cfg) {", "s32 *cfg) {\n    s32 *c;")
REPL["m4"] = [(H, H3 + "    c = cfg -= 0;\n"), (CF, "c[1] == -3")]
REPL["m5"] = [(H, H3 + "    c = cfg += 1;\n"), (CF, "c[0] == -3")]
REPL["m6"] = [(H, H3 + "    c = cfg += 1;\n"), (CF, "*c == -3")]
REPL["m7"] = [(H, H.replace("s32 *cfg) {", "s32 *cfg) {\n    s32 *c;") + "    c = cfg -= 1;\n"), (CF, "c[2] == -3"), (CALL, "TimeInfoUpdate(hn, hn->tinfo, &hn->f_3558);")]
