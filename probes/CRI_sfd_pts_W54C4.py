SCORE = ["fn_803FBE08"]
F0 = """void fn_803FBE08(SfdHn *hn) {
    if (hn->tinfo == NULL) {
        return;
    }
    fn_803FBB88(hn);
    TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);
}
"""
FA = """void fn_803FBE08(SfdHn *hn) {
    SfdTimeInfo *ti;
    s32 *cfg;

    if (hn->tinfo == NULL) {
        return;
    }
    fn_803FBB88(hn);
    ti = hn->tinfo;
    cfg = &hn->f_3554;
    TimeInfoUpdate(hn, ti, cfg);
}
"""
FB = FA.replace("    ti = hn->tinfo;\n    cfg = &hn->f_3554;\n", "    cfg = &hn->f_3554;\n    ti = hn->tinfo;\n")
PR = {
 "pl": ["opt_propagation off", "opt_lifetimes off"],
 "p": ["opt_propagation off"],
 "l": ["opt_lifetimes off"],
 "pc": ["opt_propagation off", "opt_common_subs off"],
 "pld": ["opt_propagation off", "opt_lifetimes off", "opt_dead_assignments off"],
 "plc": ["opt_propagation off", "opt_lifetimes off", "opt_common_subs off"],
}
REPL = {"base": []}
for fn, F in [("0", F0), ("a", FA), ("b", FB)]:
    if fn != "0":
        REPL["f" + fn] = [(F0, F)]
    for k, ps in PR.items():
        pre = "".join("#pragma %s\n" % p for p in ps)
        post = "".join("#pragma %s reset\n" % p.split()[0] for p in ps)
        REPL["f%s_%s" % (fn, k)] = [(F0, pre + F + post)]
        # pragma over whole inline too
        A = "static inline void TimeInfoUpdate("
        REPL["f%s_%sI" % (fn, k)] = [(A, pre + A), (F0, F + post)]
