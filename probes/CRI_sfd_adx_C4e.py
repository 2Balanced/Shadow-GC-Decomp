exec(open("probes/CRI_sfd_adx_C4a.py").read())
F = "void fn_803EDED0(SfdAdxHn *hn, u8 *buf, s32 len, s32 *out) {"
base = dict(REPL)
REPL = {}
for p in ["opt_lifetimes off", "opt_propagation off", "opt_common_subs off", "opt_loop_invariants off", "opt_strength_reduction off", "opt_dead_assignments off"]:
    for k in ["inv", "buf", "pp"]:
        REPL[k + "_" + p.split()[0]] = base[k] + [(F, "#pragma " + p + "\n" + F)]
    REPL["cur_" + p.split()[0]] = [(F, "#pragma " + p + "\n" + F)]
