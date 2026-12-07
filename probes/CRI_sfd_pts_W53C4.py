SCORE = ["fn_803FBE08"]
NL = chr(10)
T = "            t = hn->stm[hn->pts[hn->stm[0].f_14].f_38].f_20;\n"
A = "static inline void TimeInfoUpdate("
H = "static inline void TimeInfoUpdate(SfdHn *hn, SfdTimeInfo *ti, s32 *cfg) {\n    s32 chg;\n    s32 base;\n    s32 v;\n    s32 t;\n\n"
CALL = "TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);"
G1 = "static inline s32 PtsStmF20(SfdStm *stm, s32 i) {\n    stm = (SfdStm *)stm;\n    return stm[i].f_20;\n}\n\n"
G2 = "static inline s32 PtsStmF20(SfdStm *stm, s32 i) {\n    return stm[i].f_20;\n}\n\n"
G3 = "static inline s32 PtsStmF20(SfdStm *stm, s32 i) {\n    SfdStm *s = stm;\n    s = (SfdStm *)s;\n    return s[i].f_20;\n}\n\n"
G4 = "static inline s32 PtsStmF20(SfdStm *stm, s32 i) {\n    return *(s32 *)((u8 *)stm + i * sizeof(SfdStm) + 0x20);\n}\n\n"
CW = (H, H + "    cfg = (s32 *)cfg;\n")
REPL = {"base": []}
for n, g in [("g1", G1), ("g2", G2), ("g3", G3), ("g4", G4)]:
    S = [(A, g + A), (T, "            t = PtsStmF20(hn->stm, hn->pts[hn->stm[0].f_14].f_38);\n")]
    REPL[n] = S
    REPL[n + "w"] = S + [CW]
    REPL[n + "i"] = S[:1] + [(T, "            i = hn->pts[hn->stm[0].f_14].f_38;\n            t = PtsStmF20(hn->stm, i);\n"), (H, H.replace("    s32 t;\n", "    s32 t;\n    s32 i;\n"))]
REPL = {}
GS = {
 "g5": "static inline s32 PtsStmF20(SfdStm *stm, s32 i) {\n    stm = (SfdStm *)stm;\n    return *(s32 *)((u8 *)stm + (i * (s32)sizeof(SfdStm) + 0x20));\n}\n\n",
 "g6": "static inline s32 PtsStmF20(SfdStm *stm, s32 i) {\n    stm = (SfdStm *)stm;\n    return ((s32 *)stm)[i * 17 + 8];\n}\n\n",
 "g7": "static inline s32 PtsStmF20(u8 *stm, s32 i) {\n    stm = (u8 *)stm;\n    return *(s32 *)(stm + (i * 0x44 + 0x20));\n}\n\n",
 "g8": "static inline s32 PtsStmF20(SfdStm *stm, s32 i) {\n    s32 off;\n    stm = (SfdStm *)stm;\n    off = i * (s32)sizeof(SfdStm) + 0x20;\n    return *(s32 *)((u8 *)stm + off);\n}\n\n",
 "g9": "static inline s32 PtsStmF20(SfdStm *stm, s32 off) {\n    stm = (SfdStm *)stm;\n    return *(s32 *)((u8 *)stm + off);\n}\n\n",
}
for n, g in GS.items():
    arg = "(u8 *)hn->stm" if n == "g7" else "hn->stm"
    idx = "hn->pts[hn->stm[0].f_14].f_38"
    if n == "g9":
        call = "PtsStmF20(hn->stm, %s * (s32)sizeof(SfdStm) + 0x20)" % idx
    else:
        call = "PtsStmF20(%s, %s)" % (arg, idx)
    REPL[n] = [(A, g + A), (T, "            t = %s;\n" % call)]
REPL = {}
GS = {
 "h1": "static inline s32 PtsStmF20(SfdStm *stm, s32 i) {\n    stm = (SfdStm *)stm;\n    return ((s32 (*)[17])stm)[i][8];\n}\n\n",
 "h2": "static inline s32 PtsStmF20(s32 (*stm)[17], s32 i) {\n    stm = (s32 (*)[17])stm;\n    return stm[i][8];\n}\n\n",
 "h3": "static inline s32 PtsStmF20(SfdStm *stm, s32 i) {\n    s32 *p;\n    stm = (SfdStm *)stm;\n    p = &stm[i].f_20;\n    return *p;\n}\n\n",
 "h4": "static inline s32 PtsStmF20(SfdStm *stm, s32 i) {\n    stm = (SfdStm *)stm;\n    return (&stm->f_20)[i * 17];\n}\n\n",
 "h5": "static inline s32 PtsStmF20(s32 *f, s32 i) {\n    f = (s32 *)f;\n    return f[i * 17];\n}\n\n",
}
for n, g in GS.items():
    idx = "hn->pts[hn->stm[0].f_14].f_38"
    arg = {"h2": "(s32 (*)[17])hn->stm", "h5": "&hn->stm[0].f_20"}.get(n, "hn->stm")
    REPL[n] = [(A, g + A), (T, "            t = PtsStmF20(%s, %s);\n" % (arg, idx))]
H1 = [(A, GS["h1"] + A), (T, "            t = PtsStmF20(hn->stm, hn->pts[hn->stm[0].f_14].f_38);\n")]
REPL = {"h1": H1}
CF = "cfg[1] == -3"
REPL["c1"] = H1 + [(H, H.replace("s32 *cfg) {", "s32 (*cfg)[4]) {") + "    cfg = (s32 (*)[4])cfg;\n"), (CF, "cfg[0][1] == -3"), (CALL, "TimeInfoUpdate(hn, hn->tinfo, (s32 (*)[4])&hn->f_3554);")]
REPL["c2"] = H1 + [(H, H + "    cfg = (s32 *)cfg;\n"), (CF, "((s32 (*)[4])cfg)[0][1] == -3")]
REPL["c3"] = H1 + [(H, H + "    cfg = (s32 *)cfg;\n"), (CF, "*(cfg + 1) == -3")]
REPL["c4"] = H1 + [(H, H + "    cfg = (s32 *)cfg;\n")]
REPL["c5"] = H1 + [(H, H.replace("s32 *cfg) {", "s32 (*cfg)[4]) {") + "    cfg = (s32 (*)[4])cfg;\n"), (CF, "(*cfg)[1] == -3"), (CALL, "TimeInfoUpdate(hn, hn->tinfo, (s32 (*)[4])&hn->f_3554);")]
REPL["c6"] = H1 + [(H, H.replace("s32 *cfg) {", "s32 (*cfg)[4]) {")), (CF, "(*cfg)[1] == -3"), (CALL, "TimeInfoUpdate(hn, hn->tinfo, (s32 (*)[4])&hn->f_3554);")]
REPL = {"h1": H1}
REPL["k1"] = H1 + [(H, H.replace("s32 *cfg) {", "s32 *cfg, s32 k) {") + "    k = (s32)k;\n"), (CF, "cfg[k] == -3"), (CALL, "TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554, 1);")]
REPL["k2"] = H1 + [(H, H.replace("s32 *cfg) {", "s32 *cfg, s32 k) {") + "    k = (s32)k;\n    cfg = (s32 *)cfg;\n"), (CF, "cfg[k] == -3"), (CALL, "TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554, 1);")]
REPL["k3"] = H1 + [(H, H.replace("s32 *cfg) {", "s32 *cfg, s32 k) {")), (CF, "cfg[k] == -3"), (CALL, "TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554, 1);")]
REPL["k4"] = H1 + [(H, H + "    cfg = (s32 *)cfg + 1;\n"), (CF, "*cfg == -3")]
REPL["k5"] = H1 + [(H, H + "    cfg++;\n"), (CF, "*cfg == -3")]
REPL["k6"] = H1 + [(CF, "*++cfg == -3")]
