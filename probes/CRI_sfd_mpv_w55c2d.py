SCORE = ["fn_803F4084", "fn_803F83FC"]
O = """    b->pair[0].p = buf;
    p = buf + size;
    b->pair[0].len = 0;
    count--;
    for (i = 0; i < ((count < 16) ? count : 16); i++) {
        b->pair[i + 1].p = p;
        p += size;
        b->pair[i + 1].len = 0;
    }"""
A = """    b->pair[0].p = buf;
    buf += size;
    b->pair[0].len = 0;
    count--;
    for (i = 0; i < ((count < 16) ? count : 16); i++) {
        b->pair[i + 1].p = buf;
        buf += size;
        b->pair[i + 1].len = 0;
    }"""
OC = """    if (fn_803F9BE0() != 0) {
        SfdMpvSetBuf(hn, lbl_805CB5F4, lbl_805CB5F0, lbl_805CB5EC);
    }"""
D0 = """    SfdMpvWork *w;
    void *mpv;
    s32 err;
    if (fn_803FC0D8(hn, 5) == 0) {"""
REPL = {
 "a1": [(O, A), (OC, """    if (fn_803F9BE0() != 0) {
        u8 *buf = lbl_805CB5F4;
        SfdMpvSetBuf(hn, buf, lbl_805CB5F0, lbl_805CB5EC);
    }""")],
 "a2": [(O, A), (OC, """    if (fn_803F9BE0() != 0) {
        buf = lbl_805CB5F4;
        SfdMpvSetBuf(hn, buf, lbl_805CB5F0, lbl_805CB5EC);
    }"""), (D0, D0.replace("    s32 err;\n", "    s32 err;\n    u8 *buf;\n"))],
 "a3": [(O, A), (OC, """    if (fn_803F9BE0() != 0) {
        buf = lbl_805CB5F4;
        SfdMpvSetBuf(hn, buf, lbl_805CB5F0, lbl_805CB5EC);
    }"""), (D0, D0.replace("    SfdMpvWork *w;\n", "    u8 *buf;\n    SfdMpvWork *w;\n"))],
 "a4": [(O, A)],
}
F0 = "s32 fn_803F4084(SfdMpvHn *hn) {"
FE = """        SfdMpvSetBuf(hn, lbl_805CB5F4, lbl_805CB5F0, lbl_805CB5EC);
    }
    return 0;
}
"""
REPL = {}
for nm, body in [("O", O), ("A", A)]:
    for pr in ["opt_loop_invariants off", "opt_strength_reduction off", "opt_strength_reduction_strict on", "opt_unroll_loops off", "opt_lifetimes off", "optimize_for_size on", "opt_strength_reduction off\n#pragma opt_loop_invariants off"]:
        k = nm + "_" + pr.split()[0][4:] + ("2" if "\n" in pr else "")
        REPL[k] = [(O, body), (F0, "#pragma push\n#pragma " + pr + "\n" + F0), (FE, FE + "#pragma pop\n")]
