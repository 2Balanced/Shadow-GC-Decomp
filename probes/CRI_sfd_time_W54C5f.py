SCORE = ["fn_803FD3B0"]
F = """s32 fn_803FD3B0(SfdHn *hn, s32 *t, s32 *unit) {
    *t = hn->f_0FBC;
"""
E = "        HnTimeAdd((SfdHnTime *)&hn->f_0E48, t, *unit);\n"
I0 = "static inline void HnTimeAdd(SfdHnTime *tm, s32 *t, s32 unit) {\n"
ND = "s32 fn_803FD398(SfdHn *hn, s32 *t, s32 *unit) {\n"
def sc(ps):
    return [(F, "".join("#pragma %s off\n" % p for p in ps) + F), (ND, "".join("#pragma %s reset\n" % p for p in ps) + ND)]
REPL = {"base": []}
L = [(F, """s32 fn_803FD3B0(SfdHn *hn, s32 *t, s32 *unit) {
    SfdHnTime *tm = (SfdHnTime *)&hn->f_0E48;
    *t = hn->f_0FBC;
"""), (E, "        HnTimeAdd(tm, t, *unit);\n")]
W = [(I0, I0 + "    tm = (SfdHnTime *)tm;\n")]
REPL["l"] = L
REPL["w"] = W
REPL["lw"] = L + W
for k in ("l", "w", "lw"):
    for pn, ps in (("p", ["opt_propagation"]), ("pl", ["opt_propagation", "opt_lifetimes"]), ("c", ["opt_common_subs"]), ("li", ["opt_loop_invariants"])):
        REPL[k + pn] = REPL[k] + sc(ps)
BODY_OLD = """s32 fn_803FD3B0(SfdHn *hn, s32 *t, s32 *unit) {
    *t = hn->f_0FBC;
    *unit = hn->f_0FC0;
    if (*unit == 1) {
        return 0;
    }
    if (*unit == hn->f_0E78) {
        *t += hn->f_0E74;
    } else {
        HnTimeAdd((SfdHnTime *)&hn->f_0E48, t, *unit);
    }
    return 0;
}
"""
def body(wr, tmfirst):
    params = "SfdHnTime *tm, SfdHn *hn, s32 *t, s32 *unit" if tmfirst else "SfdHn *hn, s32 *t, s32 *unit, SfdHnTime *tm"
    args = "(SfdHnTime *)&hn->f_0E48, hn, t, unit" if tmfirst else "hn, t, unit, (SfdHnTime *)&hn->f_0E48"
    return """static inline s32 HnTimeGet(%s) {
%s    *t = hn->f_0FBC;
    *unit = hn->f_0FC0;
    if (*unit == 1) {
        return 0;
    }
    if (*unit == hn->f_0E78) {
        *t += hn->f_0E74;
    } else {
        HnTimeAdd(tm, t, *unit);
    }
    return 0;
}

s32 fn_803FD3B0(SfdHn *hn, s32 *t, s32 *unit) {
    return HnTimeGet(%s);
}
""" % (params, "    tm = (SfdHnTime *)tm;\n" if wr else "", args)
for wr in (0, 1):
    for tf in (0, 1):
        REPL["g%d%d" % (wr, tf)] = [(BODY_OLD, body(wr, tf))]
        REPL["g%d%dp" % (wr, tf)] = [(BODY_OLD, body(wr, tf))] + [(ND, "#pragma opt_propagation reset\n" + ND), ("s32 fn_803FD3B0(SfdHn *hn, s32 *t, s32 *unit) {\n    return", "#pragma opt_propagation off\ns32 fn_803FD3B0(SfdHn *hn, s32 *t, s32 *unit) {\n    return")]
GT = "static inline SfdHnTime *HnTm(SfdHn *hn) {\n    SfdHnTime *q = (SfdHnTime *)&hn->f_0E48;\n    return q;\n}\n\n"
def gbody(pos, wr):
    lines = ["    *t = hn->f_0FBC;\n", "    *unit = hn->f_0FC0;\n"]
    lines.insert(pos, "    tm = HnTm(hn);\n")
    return GT + """s32 fn_803FD3B0(SfdHn *hn, s32 *t, s32 *unit) {
    SfdHnTime *tm;
%s    if (*unit == 1) {
        return 0;
    }
    if (*unit == hn->f_0E78) {
        *t += hn->f_0E74;
    } else {
        HnTimeAdd(tm, t, *unit);
    }
    return 0;
}
""" % "".join(lines)
for pos in (0, 1, 2):
    for wr in (0, 1):
        v = [(BODY_OLD, gbody(pos, wr))] + (W if wr else [])
        REPL["q%d%d" % (pos, wr)] = v
        REPL["q%d%dp" % (pos, wr)] = v + sc(["opt_propagation"])
