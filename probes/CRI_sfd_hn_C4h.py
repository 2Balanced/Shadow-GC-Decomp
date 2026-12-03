exec(open("probes/CRI_sfd_hn_C4g.py").read())
SCORE = ["fn_803F917C", "fn_803F92FC"]
REPL = {
 "a": [(OLD, H + """    s32 r;
    s32 res;

    if (hn->f_004C != 3 && hn->f_004C != 4) {
        res = 0;
    } else {
        fn_803FCA38(hn, k);
        r = fn_803FDD44(hn, 7, 8, k, 0);
        res = 0;
        if (r != 0) {
            res = r;
        }
    }
    return res;
}""")],
 "b": [(OLD, H + """    s32 r;
    s32 res;

    if (hn->f_004C != 3 && hn->f_004C != 4) {
        return 0;
    }
    fn_803FCA38(hn, k);
    r = fn_803FDD44(hn, 7, 8, k, 0);
    res = 0;
    if (r != 0) {
        res = r;
    }
    return res;
}""")],
 "c": [(OLD, H + """    s32 r;
    s32 res;

    if (hn->f_004C != 3 && hn->f_004C != 4) {
        return 0;
    }
    fn_803FCA38(hn, k);
    r = fn_803FDD44(hn, 7, 8, k, 0);
    if (r != 0) {
        res = r;
    } else {
        res = 0;
    }
    return res;
}""")],
 "d": [(OLD, H + """    s32 r;

    if (hn->f_004C != 3 && hn->f_004C != 4) {
        return 0;
    }
    fn_803FCA38(hn, k);
    r = fn_803FDD44(hn, 7, 8, k, 0);
    if (r == 0) {
        r = 0;
    }
    return r;
}""")],
 "e": [(OLD, H + """    s32 r;
    s32 res = 0;

    if (hn->f_004C != 3 && hn->f_004C != 4) {
        return res;
    }
    fn_803FCA38(hn, k);
    r = fn_803FDD44(hn, 7, 8, k, 0);
    if (r != 0) {
        res = r;
    }
    return res;
}""")],
}
F = """s32 fn_803F917C(SfdHn *hn, s32 mode) {
    return SfdHnSetPause(hn, mode);
}"""
BODY = """s32 fn_803F917C(SfdHn *hn, s32 mode) {
    s32 r = 0;

    switch (mode) {
    case 2:
        if (hn->f_0048 == 4) {
            r = SfdHnPause(hn, 2);
        }
        break;
    case 1:
        if (hn->f_0054++ == 0) {
            r = SfdHnPause(hn, 1);
        }
        break;
    case 0:
        if (--hn->f_0054 == 0) {
            r = SfdHnPause(hn, 0);
        }
        break;
    }
    return r;
}"""
REPL = {"b_direct": REPL["b"] + [(F, BODY)], "a_direct": REPL["a"] + [(F, BODY)]}
