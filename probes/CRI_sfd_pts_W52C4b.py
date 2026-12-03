SCORE = ["fn_803FBE08"]
F0 = """void fn_803FBE08(SfdHn *hn) {
    if (hn->tinfo == NULL) {
        return;
    }
    fn_803FBB88(hn);
    TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);
}
"""
INL = """static inline s32 *PtsCfg(SfdHn *hn) {
    s32 *c = &hn->f_3554;
    return c;
}

static inline SfdStm *PtsStm(SfdHn *hn) {
    SfdStm *s = hn->stm;
    return s;
}

"""
T = "            t = hn->stm[hn->pts[hn->stm[0].f_14].f_38].f_20;\n"
REPL = {}
REPL["base"] = []
F1 = F0.replace("    fn_803FBB88(hn);\n    TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);", "    fn_803FBB88(hn);\n    cfg = PtsCfg(hn);\n    TimeInfoUpdate(hn, hn->tinfo, cfg);").replace("{\n    if (hn", "{\n    s32 *cfg;\n\n    if (hn", 1)
REPL["c1"] = [(F0, INL + F1)]
F2 = F0.replace("    fn_803FBB88(hn);\n    TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);", "    cfg = PtsCfg(hn);\n    fn_803FBB88(hn);\n    TimeInfoUpdate(hn, hn->tinfo, cfg);").replace("{\n    if (hn", "{\n    s32 *cfg;\n\n    if (hn", 1)
REPL["c2"] = [(F0, INL + F2)]
TS = [(T, "            stm = PtsStm(hn);\n            t = stm[hn->pts[hn->stm[0].f_14].f_38].f_20;\n"), ("    s32 t;\n\n    if (fn_803F0864", "    s32 t;\n    SfdStm *stm;\n\n    if (fn_803F0864")]
TS2 = [(T, "            stm = PtsStm(hn);\n            t = stm[hn->pts[stm[0].f_14].f_38].f_20;\n"), ("    s32 t;\n\n    if (fn_803F0864", "    s32 t;\n    SfdStm *stm;\n\n    if (fn_803F0864")]
A="static inline void TimeInfoUpdate("
REPL["s1"] = [(A, INL + A)] + TS
REPL["c1s1"] = [(A, INL + A), (F0, F1)] + TS
REPL["c2s1"] = [(A, INL + A), (F0, F2)] + TS
REPL["c1s2"] = [(A, INL + A), (F0, F1)] + TS2
REPL["c2s2"] = [(A, INL + A), (F0, F2)] + TS2
H = "static inline void TimeInfoUpdate(SfdHn *hn, SfdTimeInfo *ti, s32 *cfg) {\n    s32 chg;\n    s32 base;\n    s32 v;\n    s32 t;\n\n"
REPL["w1"] = [(H, H + "    cfg = (s32 *)cfg;\n")]
REPL["w2"] = [(H, H + "    cfg = cfg + 0;\n")]
REPL["w3"] = [(H, H.replace("s32 *cfg) {", "s32 *cfg, SfdStm *stm) {") + "    stm = (SfdStm *)stm;\n"), (T, "            t = stm[hn->pts[hn->stm[0].f_14].f_38].f_20;\n"), ("TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);", "TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554, hn->stm);")]
REPL["w4"] = [(H, H.replace("s32 *cfg) {", "s32 *cfg, SfdStm *stm) {") + "    cfg = (s32 *)cfg;\n    stm = (SfdStm *)stm;\n"), (T, "            t = stm[hn->pts[hn->stm[0].f_14].f_38].f_20;\n"), ("TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);", "TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554, hn->stm);")]
REPL["w5"] = [(H, H.replace("s32 *cfg) {", "s32 *cfg, SfdStm *stm) {")), (T, "            t = stm[hn->pts[hn->stm[0].f_14].f_38].f_20;\n"), ("TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);", "TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554, hn->stm);")]
CW = (H, H + "    cfg = (s32 *)cfg;\n")
C2 = ("TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);", "TimeInfoUpdate(hn, hn->tinfo, (s32 *)((u8 *)hn + 0x3554));")
REPL["x1"] = [CW, C2]
REPL["x2"] = [CW, ("TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);", "TimeInfoUpdate(hn, hn->tinfo, &(&hn->f_3554)[0]);")]
REPL["x3"] = [CW, C2, (T, "            t = ((s32 *)hn->stm)[hn->pts[hn->stm[0].f_14].f_38 * 17 + 8];\n")]
REPL["x4"] = [CW, (T, "            t = ((s32 *)hn->stm)[hn->pts[hn->stm[0].f_14].f_38 * 17 + 8];\n")]
REPL["x5"] = [CW, (T, "            p = (s32 *)hn->stm;\n            t = p[hn->pts[hn->stm[0].f_14].f_38 * 17 + 8];\n"), ("    s32 t;\n\n    if (fn_803F0864", "    s32 t;\n    s32 *p;\n\n    if (fn_803F0864")]
REPL["x6"] = [CW, (T, "            t = *(s32 *)((u8 *)hn->stm + hn->pts[hn->stm[0].f_14].f_38 * sizeof(SfdStm) + 0x20);\n")]
CALL = "TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);"
def sig(order, write):
    names = {"hn": "SfdHn *hn", "ti": "SfdTimeInfo *ti", "cfg": "s32 *cfg"}
    args = {"hn": "hn", "ti": "hn->tinfo", "cfg": "&hn->f_3554"}
    h2 = H.replace("SfdHn *hn, SfdTimeInfo *ti, s32 *cfg", ", ".join(names[o] for o in order))
    return [(H, h2 + ("    cfg = (s32 *)cfg;\n" if write else "")), (CALL, "TimeInfoUpdate(%s);" % ", ".join(args[o] for o in order))]
import itertools
for order in itertools.permutations(["hn", "ti", "cfg"]):
    for w in (0, 1):
        REPL["o_" + "_".join(order) + ("_w" if w else "")] = sig(order, w)
REPL["y1"] = [(H, H + "    cfg = (s32 *)cfg;\n"), (CALL, "TimeInfoUpdate(hn, hn->tinfo, (s32 *)&hn->f_3554);")]
REPL["y2"] = [(H, H + "    if (cfg == NULL) {\n        cfg = &hn->f_3554;\n    }\n")]
for i, w in enumerate(["    cfg = &cfg[0];\n", "    cfg = (s32 *)(u8 *)cfg;\n", "    cfg = (s32 *)((u8 *)cfg + 0);\n", "    cfg = cfg;\n", "    cfg = (s32 *)(void *)cfg;\n", "    cfg = (s32 *)(u32)cfg;\n"]):
    REPL["z%d" % i] = [(H, H + w)]
    REPL["zs%d" % i] = [(H, H.replace("s32 *cfg) {", "s32 *cfg, SfdStm *stm) {") + w + "    stm = (SfdStm *)stm;\n"), (T, "            t = stm[hn->pts[hn->stm[0].f_14].f_38].f_20;\n"), ("TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);", "TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554, hn->stm);")]
for p in ["opt_propagation off", "opt_common_subs off", "opt_lifetimes off", "opt_dead_assignments off", "opt_loop_invariants off", "opt_strength_reduction off"]:
    nm = p.split()[0].replace("opt_", "")
    reset = "#pragma %s reset\n" % p.split()[0]
    for base in ("w3", "base"):
        REPL["p_%s_%s" % (nm, base)] = REPL[base] + [(F0, "#pragma %s\n" % p + F0 + reset)] if base == "base" else [r for r in REPL["w3"] if r[0] != "TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);"] + [(F0, "#pragma %s\n" % p + F0.replace("TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);", "TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554, hn->stm);") + reset)]
TD = "typedef struct PtsCfgArr {\n    s32 v[3];\n} PtsCfgArr;\n\n"
for wn, w in [("", ""), ("w", "    cfg = (s32 *)cfg;\n")]:
    REPL["arr" + wn] = [(H, TD + H + w), (CALL, "TimeInfoUpdate(hn, hn->tinfo, ((PtsCfgArr *)&hn->f_3554)->v);")]
    REPL["arrs" + wn] = [(H, TD + H.replace("s32 *cfg) {", "s32 *cfg, SfdStm *stm) {") + w + "    stm = (SfdStm *)stm;\n"), (T, "            t = stm[hn->pts[hn->stm[0].f_14].f_38].f_20;\n"), (CALL, "TimeInfoUpdate(hn, hn->tinfo, ((PtsCfgArr *)&hn->f_3554)->v, hn->stm);")]
    REPL["ptr" + wn] = [(H, TD + H.replace("s32 *cfg) {", "PtsCfgArr *cfg) {") + w.replace("s32 *", "PtsCfgArr *")), ("cfg[1] == -3", "cfg->v[1] == -3"), (CALL, "TimeInfoUpdate(hn, hn->tinfo, (PtsCfgArr *)&hn->f_3554);")]
S = [(T, "            t = stm[hn->pts[hn->stm[0].f_14].f_38].f_20;\n")]
HS = H.replace("s32 *cfg) {", "s32 *cfg, SfdStm *stm) {")
SW = "    stm = (SfdStm *)stm;\n"
FN = "    fn_803FBB88(hn);\n    TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);\n"
DECL = ("void fn_803FBE08(SfdHn *hn) {\n", "void fn_803FBE08(SfdHn *hn) {\n    s32 *cfg;\n    u8 *b;\n")
vs = {
 "m1": "    fn_803FBB88(hn);\n    cfg = (s32 *)((u8 *)hn + 0x3554);\n    TimeInfoUpdate(hn, hn->tinfo, cfg, hn->stm);\n",
 "m2": "    fn_803FBB88(hn);\n    b = (u8 *)hn;\n    cfg = (s32 *)(b += 0x3554);\n    TimeInfoUpdate(hn, hn->tinfo, cfg, hn->stm);\n",
 "m3": "    fn_803FBB88(hn);\n    cfg = &hn->f_3554;\n    TimeInfoUpdate(hn, hn->tinfo, cfg, hn->stm);\n",
 "m4": "    fn_803FBB88(hn);\n    TimeInfoUpdate(hn, hn->tinfo, cfg = &hn->f_3554, hn->stm);\n",
}
for k, v in vs.items():
    REPL[k] = [(H, HS + SW)] + S + [(FN, v), DECL]
INW = [("    if (fn_803F0864(hn) != 0) {\n        return;\n    }\n    chg = 0;\n", "    if (fn_803F0864(hn) != 0) {\n        return;\n    }\n    c = cfg += 0;\n    chg = 0;\n"), ("cfg[1] == -3", "c[1] == -3"), ("    s32 t;\n\n    if (fn_", "    s32 t;\n    s32 *c;\n\n    if (fn_")]
REPL["m5"] = [(H, HS.replace("    s32 t;\n\n", "    s32 t;\n    s32 *c;\n\n") + SW)] + S + [(FN, "    fn_803FBB88(hn);\n    TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554, hn->stm);\n")]
