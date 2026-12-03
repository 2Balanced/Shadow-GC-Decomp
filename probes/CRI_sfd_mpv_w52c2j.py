SCORE = ["fn_803F4D04"]
REPL = {}
T0 = """    SfdMpvWork *w = hn->work;
    s32 r = 0;
    switch (w->x074) {
    case 2:
        if (type == 2 || type == 3) {"""
REPL["q1"] = [(T0, """    SfdMpvWork *w = hn->work;
    s32 st = w->x074;
    s32 r = 0;
    switch (st) {
    case 2:
        if (type == 2 || type == 3) {""")]
REPL["q2"] = [(T0, """    s32 st = hn->work->x074;
    s32 r = 0;
    switch (st) {
    case 2:
        if (type == 2 || type == 3) {""")]
REPL["q3"] = [(T0, """    SfdMpvWork *w = hn->work;
    s32 r = 0;
    s32 st = w->x074;
    switch (st) {
    case 2:
        if (type == 2 || type == 3) {""")]
REPL["q4"] = [(T0, """    SfdMpvWork *w = hn->work;
    s32 r;
    r = 0;
    switch (w->x074) {
    case 2:
        if (type == 2 || type == 3) {""")]
REPL["q5"] = [(T0, """    s32 r = 0;
    SfdMpvWork *w = hn->work;
    switch (w->x074) {
    case 2:
        if (type == 2 || type == 3) {""")]
FN = "s32 fn_803F4D04(SfdMpvHn *hn, SfdChunk *ck) {\n"
NXT = "static inline void SfdMpvFrmSet(SfdMpvHn *hn, SfdMpvFrm *fr) {\n"
for p in ["opt_propagation off", "opt_dead_assignments off", "opt_common_subs off", "opt_lifetimes off", "opt_loop_invariants off"]:
    nm = p.split()[0].replace("opt_", "")
    for q in ["q1", "q4"]:
        REPL[q + nm] = REPL[q] + [(FN, "#pragma %s\n" % p + FN), (NXT, "#pragma %s reset\n" % p.split()[0] + NXT)]
