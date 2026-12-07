SCORE = ["fn_803F4084", "fn_803F83FC"]
O = """    b->pair[0].p = buf;
    p = buf + size;
    b->pair[0].len = 0;
    count--;"""
D = """    p = buf;
    b->pair[0].p = p;
    p += size;
    b->pair[0].len = 0;
    count--;"""
F0 = "s32 fn_803F4084(SfdMpvHn *hn) {"
FE = """        SfdMpvSetBuf(hn, lbl_805CB5F4, lbl_805CB5F0, lbl_805CB5EC);
    }
    return 0;
}
"""
def prag(p):
    return [(F0, "#pragma push\n#pragma " + p + "\n" + F0), (FE, FE + "#pragma pop\n")]
REPL = {
 "D": [(O, D)],
 "D_life": [(O, D)] + prag("opt_lifetimes off"),
 "D_life_prop": [(O, D)] + prag("opt_lifetimes off\n#pragma opt_propagation off"),
 "D_prop": [(O, D)] + prag("opt_propagation off"),
 "O_life_prop": prag("opt_lifetimes off\n#pragma opt_propagation off"),
}
OL = """    b->pair[0].p = buf;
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
REPL = {"A": [(OL, A)], "A_life": [(OL, A)] + prag("opt_lifetimes off")}
S0 = "static inline s32 SfdMpvSetBuf(SfdMpvHn *hn, u8 *buf, s32 count, s32 size) {"
S1 = "static inline s32 SfdMpvFrmLess(SfdMpvFrm *a, SfdMpvFrm *b) {"
def iprag(p):
    return [(S0, "#pragma push\n#pragma " + p + "\n" + S0), (S1, "#pragma pop\n" + S1)]
REPL = {"A_ilife": [(OL, A)] + iprag("opt_lifetimes off"),
        "A_ilife2": [(OL, A)] + iprag("opt_lifetimes off") + prag("opt_lifetimes off"),
        "O_ilife2": iprag("opt_lifetimes off") + prag("opt_lifetimes off"),
        "D_ilife2": [(O, D)] + iprag("opt_lifetimes off") + prag("opt_lifetimes off"),
        }
REPL = {"A": [(OL, A)]}
REPL = {"A_prop": [(OL, A)] + prag("opt_propagation off"), "A_life": [(OL, A)] + prag("opt_lifetimes off"), "A_ilife2": [(OL, A)] + iprag("opt_lifetimes off") + prag("opt_lifetimes off")}
