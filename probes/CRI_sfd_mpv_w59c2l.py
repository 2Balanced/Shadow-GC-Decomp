# wave 59 C2: fn_803F5F78 single pragmas (after the wave 59 TcNext/6A70 changes).
SCORE = ["fn_803F5F78"]
A = "s32 fn_803F5F78(SfdMpvHn *hn, SfdChunk *ck, SfdSj *sj, s32 code, s32 *res) {"
B = "void fn_803F5AA8(SfdMpvHn *hn, SfdMpvPic *pic, s32 reset) {"
def prag(p):
    return [(A, "#pragma %s\n" % p + A), (B, "#pragma %s reset\n" % p.split()[0] + B)]
REPL = {"base": []}
for p in ["opt_lifetimes off", "opt_dead_assignments off", "opt_propagation off", "opt_common_subs off", "opt_loop_invariants off", "opt_pointer_analysis on", "opt_strength_reduction off"]:
    REPL[p.split()[0][4:]] = prag(p)
