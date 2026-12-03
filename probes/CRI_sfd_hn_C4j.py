exec(open("probes/CRI_sfd_hn_C4base.py").read())
I = '#include "CRI/c7.h"\n'
REPL = {}
for p in ["opt_lifetimes off", "opt_propagation off", "opt_common_subs off", "opt_loop_invariants off", "opt_dead_assignments off", "opt_strength_reduction off", "opt_pointer_analysis on", "opt_dead_code off", "opt_unroll_loops off"]:
    REPL["top_" + p.split()[0]] = [(I, I + "#pragma " + p + "\n")]
    REPL["fn_" + p.split()[0]] = [("void fn_803FB090(SfdHn *hn) {\n    s32 st", "#pragma " + p + "\nvoid fn_803FB090(SfdHn *hn) {\n    s32 st")]
