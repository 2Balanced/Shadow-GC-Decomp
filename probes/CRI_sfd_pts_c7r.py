SCORE = ["fn_803FBE08"]
A = """void fn_803FBE08(SfdHn *hn) {
    if (hn->tinfo == NULL) {
        return;
    }
    fn_803FBB88(hn);
    TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);
}"""
T = "            t = hn->stm[hn->pts[hn->stm[0].f_14].f_38].f_20;"
REPL = {}
REPL["a"] = [(A, """void fn_803FBE08(SfdHn *hn) {
    s32 *cfg;
    if (hn->tinfo == NULL) {
        return;
    }
    fn_803FBB88(hn);
    cfg = &hn->f_3554;
    TimeInfoUpdate(hn, hn->tinfo, cfg);
}""")]
REPL["b"] = [(A, """void fn_803FBE08(SfdHn *hn) {
    s32 *cfg;
    SfdTimeInfo *ti;
    if (hn->tinfo == NULL) {
        return;
    }
    fn_803FBB88(hn);
    ti = hn->tinfo;
    cfg = &hn->f_3554;
    TimeInfoUpdate(hn, ti, cfg);
}""")]
S = ("            t = hn->stm[hn->pts[hn->stm[0].f_14].f_38].f_20;", "            stm = hn->stm;\n            t = stm[hn->pts[stm[0].f_14].f_38].f_20;")
SD = ("    s32 t;\n\n    if (fn_803F0864(hn) != 0) {", "    s32 t;\n    SfdStm *stm;\n\n    if (fn_803F0864(hn) != 0) {")
for k in ("a", "b"):
    REPL[k + "s"] = REPL[k] + [S, SD]
REPL["w"] = [(A, """void fn_803FBE08(SfdHn *hn) {
    void *p = hn->tinfo;
    if (p == NULL) {
        return;
    }
    fn_803FBB88(hn);
    p = &hn->f_3554;
    TimeInfoUpdate(hn, hn->tinfo, p);
}""")]
REPL["w2"] = [(A, """void fn_803FBE08(SfdHn *hn) {
    s32 *p = (s32 *)hn->tinfo;
    if (p == NULL) {
        return;
    }
    fn_803FBB88(hn);
    p = &hn->f_3554;
    TimeInfoUpdate(hn, hn->tinfo, p);
}""")]
REPL["ws"] = REPL["w"] + [S, SD]
P = [("void fn_803FBE08(SfdHn *hn) {", "#pragma opt_propagation off\nvoid fn_803FBE08(SfdHn *hn) {")]
def endp(src):
    return (src, src + "\n#pragma opt_propagation reset")
REPL["P0"] = P + [endp(A)]
REPL["Ps"] = P + [endp(A), S, SD]
H = ("/* Recomputes the timing object", "static inline s32 *SfdHnTm(SfdHn *hn) {\n    return &hn->f_3554;\n}\n\n/* Recomputes the timing object")
REPL["h"] = [H, (A, A.replace("&hn->f_3554", "SfdHnTm(hn)"))]
REPL["hP"] = [H, (A, A.replace("&hn->f_3554", "SfdHnTm(hn)") + "\n#pragma opt_propagation reset")] + P
REPL["hPs"] = REPL["hP"] + [S, SD]
REPL["hs"] = REPL["h"] + [S, SD]
I0 = "static inline void TimeInfoUpdate(SfdHn *hn, SfdTimeInfo *ti, s32 *cfg) {\n    s32 chg;\n"
I1 = "static inline void TimeInfoUpdate(SfdHn *hn) {\n    SfdTimeInfo *ti = hn->tinfo;\n    s32 *cfg = &hn->f_3554;\n    s32 chg;\n"
R0 = "    if (chg) {\n        TimeInfoRecalc(hn->tinfo);\n    }"
R1 = "    if (chg) {\n        ti = hn->tinfo;\n        TimeInfoRecalc(ti);\n    }"
C0 = "    TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);"
C1 = "    TimeInfoUpdate(hn);"
REPL["L"] = [(I0, I1), (R0, R1), (C0, C1)]
REPL["LP"] = REPL["L"] + P + [(A.replace(C0, C1), A.replace(C0, C1) + "\n#pragma opt_propagation reset")]
REPL["LPs"] = REPL["LP"] + [S, SD]
REPL["Ls"] = REPL["L"] + [S, SD]
