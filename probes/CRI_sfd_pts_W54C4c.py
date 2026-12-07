SCORE = ["fn_803FBE08"]
F0 = """void fn_803FBE08(SfdHn *hn) {
    if (hn->tinfo == NULL) {
        return;
    }
    fn_803FBB88(hn);
    TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);
}
"""
H = "static inline void TimeInfoUpdate(SfdHn *hn, SfdTimeInfo *ti, s32 *cfg) {\n    s32 chg;\n    s32 base;\n    s32 v;\n    s32 t;\n\n"
A = "static inline void TimeInfoUpdate("
WS = {"h": "    hn = (SfdHn *)hn;\n", "hc": "    hn = (SfdHn *)hn;\n    cfg = (s32 *)cfg;\n", "ht": "    hn = (SfdHn *)hn;\n    ti = (SfdTimeInfo *)ti;\n", "hct": "    hn = (SfdHn *)hn;\n    cfg = (s32 *)cfg;\n    ti = (SfdTimeInfo *)ti;\n"}
PR = {"": [], "p": ["opt_propagation off"], "pl": ["opt_propagation off", "opt_lifetimes off"], "l": ["opt_lifetimes off"]}
REPL = {"base": []}
for wn, w in WS.items():
    for k, ps in PR.items():
        pre = "".join("#pragma %s\n" % p for p in ps)
        post = "".join("#pragma %s reset\n" % p.split()[0] for p in ps)
        REPL["%s_%s" % (wn, k)] = [(H, H + w), (F0, pre + F0 + post)]
        REPL["%s_%sI" % (wn, k)] = [(A, pre + A), (H, H + w), (F0, F0 + post)]
REPL = {"base": [], "o0": [(F0, "#pragma optimization_level 1\n" + F0 + "#pragma optimization_level reset\n")]}
