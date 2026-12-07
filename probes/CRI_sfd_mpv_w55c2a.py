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
B = """    b->pair[0].p = buf;
    b->pair[0].len = 0;
    p = buf + size;
    count--;
    for (i = 0; i < ((count < 16) ? count : 16); i++) {
        b->pair[i + 1].p = p;
        p += size;
        b->pair[i + 1].len = 0;
    }"""
C = """    b->pair[0].p = p = buf;
    p += size;
    b->pair[0].len = 0;
    count--;
    for (i = 0; i < ((count < 16) ? count : 16); i++) {
        b->pair[i + 1].p = p;
        p += size;
        b->pair[i + 1].len = 0;
    }"""
D = """    p = buf;
    b->pair[0].p = p;
    p += size;
    b->pair[0].len = 0;
    count--;
    for (i = 0; i < ((count < 16) ? count : 16); i++) {
        b->pair[i + 1].p = p;
        p += size;
        b->pair[i + 1].len = 0;
    }"""
REPL = {"base": [], "A": [(O, A)], "B": [(O, B)], "C": [(O, C)], "D": [(O, D)]}
F0 = "s32 fn_803F4084(SfdMpvHn *hn) {"
FE = """        SfdMpvSetBuf(hn, lbl_805CB5F4, lbl_805CB5F0, lbl_805CB5EC);
    }
    return 0;
}
"""
REPL = {}
for nm, body in [("O", O), ("B", B), ("C", C), ("D", D)]:
    for pr in ["opt_propagation off", "opt_lifetimes off", "opt_common_subs off", "opt_dead_assignments off", "opt_copy_propagation off"]:
        k = nm + "_" + pr.split()[0][4:]
        REPL[k] = [(O, body) if body is not O else (F0, F0), (F0, "#pragma push\n#pragma " + pr + "\n" + F0), (FE, FE + "#pragma pop\n")]
REPL = {"A": [(O, A)]}
I0 = "static inline s32 SfdMpvSetBuf(SfdMpvHn *hn, u8 *buf, s32 count, s32 size) {"
I1 = """static inline s32 SfdMpvFrmLess("""
REPL = {}
for pr in ["opt_propagation off", "opt_lifetimes off", "opt_dead_assignments off"]:
    k = pr.split()[0][4:]
    REPL["A_f_" + k] = [(O, A), (F0, "#pragma push\n#pragma " + pr + "\n" + F0), (FE, FE + "#pragma pop\n")]
    REPL["A_i_" + k] = [(O, A), (I0, "#pragma push\n#pragma " + pr + "\n" + I0), (I1, "#pragma pop\n" + I1)]
