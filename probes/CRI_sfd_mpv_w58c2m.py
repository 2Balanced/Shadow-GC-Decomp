SCORE = ["fn_803F6A70"]
HEAD = """s32 fn_803F6A70(SfdMpvHn *hn, SfdSj *sj) {
    SfdMpvWork *w = hn->work;
    SfdMpvTc *tc;
    SfdMpvTc *base;
    SfdMpvTcv v;
    SfdChunk ck;
    s32 b;
    s32 a;
    s32 b2;
    s32 a2;
    s32 d;
    s32 r;
"""
OLDBODY = """    if (fn_803FC0D8(hn, 6) == 0) {
        {
            SfdMpvTc *p = &hn->tm.tc68;
            SfdMpvTc *q = &hn->tm.tc3c;
            tc = p++;
            base = q++;
        }
        if (tc->valid == 0) {
            d = 0;
        } else {
            SfdMpvTcNext(tc, &v);
            v.tref = 0;
            fn_803FCE40(&v, &a, &b);
            d = a - base->x24;
        }
    } else {
        if (hn->x000[3] != &lbl_80518560) {
            a2 = 0;
            b2 = 44100;
        } else if (fn_803F05D0(hn, &a2, &b2) == 0) {
            d = -1;
            goto check;
        }
        hn->tm.x1F0 += a2;
        d = fn_80402344(hn->tm.x1F0, hn->tm.tc3c.x28, b2) - hn->tm.x164;
        if (d < 0) {
            d = 0;
        }
    }
check:
    if (d < 0) {
        r = -1;
    } else {
        if (d > 0) {
            fn_803F0734(hn);
            w->x088++;
        }
        fn_803FD904(&hn->tm.tc3c, 0x7FFFFFFF);
        fn_803FD904(&hn->tm.tc68, -1);
        w->x078 = 0xC0;
        r = 0;
    }
    if (r == -1) {
        return -1;
    }
"""
VID = """    if (fn_803FC0D8(hn, 6) == 0) {
        {
            SfdMpvTc *p = &hn->tm.tc68;
            SfdMpvTc *q = &hn->tm.tc3c;
            tc = p++;
            base = q++;
        }
        if (tc->valid == 0) {
            d = 0;
        } else {
            SfdMpvTcNext(tc, &v);
            v.tref = 0;
            fn_803FCE40(&v, &a, &b);
            d = a - base->x24;
        }
    } else {
"""
TAIL = """    if (d > 0) {
        fn_803F0734(hn);
        w->x088++;
    }
    fn_803FD904(&hn->tm.tc3c, 0x7FFFFFFF);
    fn_803FD904(&hn->tm.tc68, -1);
    w->x078 = 0xC0;
"""
A_BODY = VID + """        if (hn->x000[3] != &lbl_80518560) {
            a2 = 0;
            b2 = 44100;
        } else if (fn_803F05D0(hn, &a2, &b2) == 0) {
            d = -1;
            goto check;
        }
        hn->tm.x1F0 += a2;
        d = fn_80402344(hn->tm.x1F0, hn->tm.tc3c.x28, b2) - hn->tm.x164;
        if (d < 0) {
            d = 0;
        }
    check:
        if (d < 0) {
            r = -1;
            goto done;
        }
    }
""" + TAIL + """    r = 0;
done:
    if (r == -1) {
        return -1;
    }
"""
AUD = """static inline s32 SfdMpvAudDelta(SfdMpvHn *hn) {
    s32 b2;
    s32 a2;
    s32 d;
    if (hn->x000[3] != &lbl_80518560) {
        a2 = 0;
        b2 = 44100;
    } else if (fn_803F05D0(hn, &a2, &b2) == 0) {
        return -1;
    }
    hn->tm.x1F0 += a2;
    d = fn_80402344(hn->tm.x1F0, hn->tm.tc3c.x28, b2) - hn->tm.x164;
    if (d < 0) {
        d = 0;
    }
    return d;
}

"""
B_BODY = VID + """        d = SfdMpvAudDelta(hn);
        if (d < 0) {
            r = -1;
            goto done;
        }
    }
""" + TAIL + """    r = 0;
done:
    if (r == -1) {
        return -1;
    }
"""
SYNC = """static inline s32 SfdMpvSync(SfdMpvHn *hn, SfdMpvWork *w) {
    SfdMpvTc *tc;
    SfdMpvTc *base;
    SfdMpvTcv v;
    s32 b;
    s32 a;
    s32 d;
""" + VID + """        d = SfdMpvAudDelta(hn);
        if (d < 0) {
            return -1;
        }
    }
""" + TAIL + """    return 0;
}

"""
C_HEAD = """s32 fn_803F6A70(SfdMpvHn *hn, SfdSj *sj) {
    SfdMpvWork *w = hn->work;
    SfdChunk ck;
"""
C_BODY = """    if (SfdMpvSync(hn, w) == -1) {
        return -1;
    }
"""
REPL = {"base": []}
REPL["A"] = [(OLDBODY, A_BODY)]
REPL["B"] = [(HEAD + OLDBODY, AUD + HEAD.replace("    s32 b2;\n    s32 a2;\n", "") + B_BODY)]
REPL["C"] = [(HEAD + OLDBODY, AUD + SYNC + C_HEAD + C_BODY)]
REPL["Cr"] = [(HEAD + OLDBODY, AUD + SYNC + C_HEAD + "    s32 r;\n" + "    r = SfdMpvSync(hn, w);\n    if (r == -1) {\n        return -1;\n    }\n")]
