SCORE = ["fn_803F92FC"]
OLD = """static inline s32 SfdHnPause(SfdHn *hn, s32 k) {
    s32 r;

    if (hn->f_004C != 3 && hn->f_004C != 4) {
        return 0;
    }
    fn_803FCA38(hn, k);
    r = fn_803FDD44(hn, 7, 8, k, 0);
    if (r != 0) {
        return r;
    }
    return 0;
}"""
H = "static inline s32 SfdHnPause(SfdHn *hn, s32 k) {\n"
REPL = {
 "base": [],
 "res1": [(OLD, H + """    s32 r;
    s32 res;

    if (hn->f_004C == 3 || hn->f_004C == 4) {
        fn_803FCA38(hn, k);
        r = fn_803FDD44(hn, 7, 8, k, 0);
        res = 0;
        if (r != 0) {
            res = r;
        }
    } else {
        res = 0;
    }
    return res;
}""")],
 "res2": [(OLD, H + """    s32 r;
    s32 res = 0;

    if (hn->f_004C == 3 || hn->f_004C == 4) {
        fn_803FCA38(hn, k);
        r = fn_803FDD44(hn, 7, 8, k, 0);
        if (r != 0) {
            res = r;
        }
    }
    return res;
}""")],
 "res3": [(OLD, H + """    s32 r;

    if (hn->f_004C != 3 && hn->f_004C != 4) {
        return 0;
    }
    fn_803FCA38(hn, k);
    r = fn_803FDD44(hn, 7, 8, k, 0);
    return (r != 0) ? r : 0;
}""")],
 "res4": [(OLD, H + """    s32 r;

    if (hn->f_004C == 3 || hn->f_004C == 4) {
        fn_803FCA38(hn, k);
        if ((r = fn_803FDD44(hn, 7, 8, k, 0)) != 0) {
            return r;
        }
        return 0;
    }
    return 0;
}""")],
 "res5": [(OLD, H + """    s32 r;

    if (hn->f_004C != 3 && hn->f_004C != 4) {
        return 0;
    }
    fn_803FCA38(hn, k);
    r = fn_803FDD44(hn, 7, 8, k, 0);
    if (r == 0) {
        return 0;
    }
    return r;
}""")],
 "res6": [(OLD, H + """    s32 r;

    if (hn->f_004C != 3 && hn->f_004C != 4) {
        return 0;
    }
    fn_803FCA38(hn, k);
    r = fn_803FDD44(hn, 7, 8, k, 0);
    if (r != 0) {
        return r;
    } else {
        return 0;
    }
}""")],
}
