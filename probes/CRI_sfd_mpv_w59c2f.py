# wave 59 C2: fn_803F770C single pragmas after the wave 59 changes.
SCORE = ["fn_803F770C"]
A = "s32 fn_803F770C(SfdMpvHn *hn, s32 *len, s32 *pcode, s32 *more) {"
B = "s32 fn_803F7368(SfdSjInfo *si, u32 code, u8 *q) {"
def prag(p):
    return [(A, "#pragma %s off\n" % p + A), (B, "#pragma %s reset\n" % p + B)]
REPL = {"base": []}
for p in ["opt_lifetimes", "opt_dead_assignments", "opt_propagation", "opt_common_subs", "opt_loop_invariants", "opt_strength_reduction"]:
    REPL[p[4:]] = prag(p)
REPL["pa_on"] = [(A, "#pragma opt_pointer_analysis on\n" + A), (B, "#pragma opt_pointer_analysis reset\n" + B)]
