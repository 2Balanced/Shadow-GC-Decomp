SCORE = ["fn_803FBE08"]
F0 = """void fn_803FBE08(SfdHn *hn) {
    if (hn->tinfo == NULL) {
        return;
    }
    fn_803FBB88(hn);
    TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);
}
"""
V = {}
V["r1"] = """void fn_803FBE08(SfdHn *hn) {
    SfdTimeInfo *t0 = hn->tinfo;
    s32 *cfg;

    if (t0 == NULL) {
        return;
    }
    fn_803FBB88(hn);
    cfg = &hn->f_3554;
    if (t0 == NULL) {
        cfg = NULL;
    }
    TimeInfoUpdate(hn, hn->tinfo, cfg);
}
"""
V["r2"] = """void fn_803FBE08(SfdHn *hn) {
    SfdTimeInfo *t0 = hn->tinfo;
    s32 *cfg;

    if (t0 == NULL) {
        return;
    }
    fn_803FBB88(hn);
    cfg = (t0 != NULL) ? &hn->f_3554 : NULL;
    TimeInfoUpdate(hn, hn->tinfo, cfg);
}
"""
V["r3"] = """void fn_803FBE08(SfdHn *hn) {
    s32 *cfg;
    s32 k = 1;

    if (hn->tinfo == NULL) {
        return;
    }
    fn_803FBB88(hn);
    cfg = &hn->f_3554;
    if (k == 0) {
        cfg = NULL;
    }
    TimeInfoUpdate(hn, hn->tinfo, cfg);
}
"""
V["r4"] = """void fn_803FBE08(SfdHn *hn) {
    s32 *cfg;

    if (hn->tinfo == NULL) {
        return;
    }
    fn_803FBB88(hn);
    cfg = &hn->f_3554;
    if (cfg == NULL) {
        cfg = &hn->f_3554;
    }
    TimeInfoUpdate(hn, hn->tinfo, cfg);
}
"""
V["r5"] = """void fn_803FBE08(SfdHn *hn) {
    s32 *cfg;

    if (hn->tinfo == NULL) {
        return;
    }
    fn_803FBB88(hn);
    cfg = &hn->f_3554;
    if (hn == NULL) {
        cfg = &hn->f_3554;
    }
    TimeInfoUpdate(hn, hn->tinfo, cfg);
}
"""
PR = {"": [], "pl": ["opt_propagation off", "opt_lifetimes off"]}
REPL = {"base": []}
for n, f in V.items():
    for k, ps in PR.items():
        pre = "".join("#pragma %s\n" % p for p in ps)
        post = "".join("#pragma %s reset\n" % p.split()[0] for p in ps)
        REPL["%s_%s" % (n, k)] = [(F0, pre + f + post)]
