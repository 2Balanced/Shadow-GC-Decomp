SCORE = ["fn_803FCA38"]
OLD = """    s32 num;
    s32 rate;
    s32 n;
    s32 st;

    switch (kind) {
    case 2:
        HnRate(hn, &num, &rate);
        n = fn_80402344(lbl_805CABA8.f_190[10], num, rate);
        fn_803F1358(&st);
        hn->f_0FD8 += n;
        hn->f_0FFC += n;
        fn_803F1338(&st);
        n = fn_80402344(hn->time_unit, num, rate);
        fn_803F1358(&st);
        hn->time_acc += n;
        fn_803F1338(&st);
        break;
    }
"""
INL = """static inline void HnAddPlay(SfdHn *hn, s32 n) {
    s32 st;

    fn_803F1358(&st);
    hn->f_0FD8 += n;
    hn->f_0FFC += n;
    fn_803F1338(&st);
}

static inline void HnAddTime(SfdHn *hn, s32 n) {
    s32 st;

    fn_803F1358(&st);
    hn->time_acc += n;
    fn_803F1338(&st);
}

"""
FN = "void fn_803FCA38(SfdHn *hn, s32 kind) {\n"
def body(case1, mode):
    s = "    s32 num;\n    s32 rate;\n    s32 n;\n\n    switch (kind) {\n" + ("    case 1:\n        break;\n" if case1 else "") + "    case 2:\n        HnRate(hn, &num, &rate);\n"
    if mode == "inl":
        s += "        HnAddPlay(hn, fn_80402344(lbl_805CABA8.f_190[10], num, rate));\n        HnAddTime(hn, fn_80402344(hn->time_unit, num, rate));\n"
    elif mode == "inl2":
        s += "        n = fn_80402344(lbl_805CABA8.f_190[10], num, rate);\n        HnAddPlay(hn, n);\n        n = fn_80402344(hn->time_unit, num, rate);\n        HnAddTime(hn, n);\n"
    else:
        s += "        n = fn_80402344(lbl_805CABA8.f_190[10], num, rate);\n        {\n            s32 st;\n            fn_803F1358(&st);\n            hn->f_0FD8 += n;\n            hn->f_0FFC += n;\n            fn_803F1338(&st);\n        }\n        n = fn_80402344(hn->time_unit, num, rate);\n        {\n            s32 st;\n            fn_803F1358(&st);\n            hn->time_acc += n;\n            fn_803F1338(&st);\n        }\n"
    return s + "        break;\n    }\n"
REPL = {}
for c in (0, 1):
    for m in ("inl", "inl2", "blk"):
        r = [(OLD, body(c, m))]
        if m != "blk":
            r.append((FN, INL + FN))
        REPL["%s%d" % (m, c)] = r
