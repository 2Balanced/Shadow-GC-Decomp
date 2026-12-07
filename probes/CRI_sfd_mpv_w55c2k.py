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
W = """    b->pair[0].p = buf;
    buf += size;
    b->pair[0].len = 0;
    count--;
    for (i = 0, pp = &b->pair[1]; i < ((count < 16) ? count : 16); i++, pp++) {
        pp->p = buf;
        buf += size;
        pp->len = 0;
    }"""
WP = """    b->pair[0].p = buf;
    p = buf + size;
    b->pair[0].len = 0;
    count--;
    for (i = 0, pp = &b->pair[1]; i < ((count < 16) ? count : 16); i++, pp++) {
        pp->p = p;
        p += size;
        pp->len = 0;
    }"""
D0 = "    u8 *p;\n    if (buf == NULL || count == 0 || size == 0) {"
D1 = "    u8 *p;\n    SfdMpvPair *pp;\n    if (buf == NULL || count == 0 || size == 0) {"
F0 = "s32 fn_803F4084(SfdMpvHn *hn) {"
FE = """        SfdMpvSetBuf(hn, lbl_805CB5F4, lbl_805CB5F0, lbl_805CB5EC);
    }
    return 0;
}
"""
G0 = "s32 fn_803F83FC(SfdMpvHn *hn, u8 *buf, s32 count, s32 size) {"
GE = """    return SfdMpvSetBuf(hn, buf, count, size);
}
"""
REPL = {}
for nm, body in [("A", A), ("W", W), ("WP", WP)]:
    for pr in ["", "opt_strength_reduction off", "opt_loop_invariants off", "opt_strength_reduction off\n#pragma opt_loop_invariants off"]:
        k = nm + "_" + ("_".join(x.split()[-2][4:] for x in pr.split("\n")) if pr else "none")
        r = [(O, body), (D0, D1)]
        if pr:
            r += [(F0, "#pragma push\n#pragma " + pr + "\n" + F0), (FE, FE + "#pragma pop\n"),
                  (G0, "#pragma push\n#pragma " + pr + "\n" + G0), (GE, GE + "#pragma pop\n")]
        REPL[k] = r
