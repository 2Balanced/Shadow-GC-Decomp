SYMBOLS = {"fn_803CDC54": "void fn_803CDC54(AxrnaHn *hn, int vol) {"}
TAIL = """    if (vol == hn->vol) {
        return;
    }
    hn->vol = vol;
    for (i = 0; i < hn->nch; i++) {
        fn_803CDB50();
        if (hn->vc[i] != 0) {
            fn_8038A358(hn->vc[i], vol);
        }
        fn_803CDB30();
    }
"""
HEAD = """    int i;
    if (hn == 0) {
        return;
    }
"""
V = {}
V["ifs"] = HEAD + """    if (vol > 0) {
        vol = 0;
    }
    if (vol < -999) {
        vol = -999;
    }
""" + TAIL
V["ifs2"] = HEAD + """    if (vol >= 0) {
        vol = 0;
    }
    if (vol <= -999) {
        vol = -999;
    }
""" + TAIL
V["one"] = HEAD + """    vol = MAX(vol < 0 ? vol : 0, -999);
""" + TAIL
V["tmp"] = HEAD + """    {
        int t = MIN(vol, 0);
        vol = MAX(t, -999);
    }
""" + TAIL
V["ptrloop"] = """    int i;
    void **vc;
    if (hn == 0) {
        return;
    }
    vol = MIN(vol, 0);
    vol = MAX(vol, -999);
    if (vol == hn->vol) {
        return;
    }
    hn->vol = vol;
    for (i = 0, vc = hn->vc; i < hn->nch; i++, vc++) {
        fn_803CDB50();
        if (*vc != 0) {
            fn_8038A358(*vc, vol);
        }
        fn_803CDB30();
    }
"""
V["ptrloop2"] = """    void **vc;
    int i;
    if (hn == 0) {
        return;
    }
    vol = MIN(vol, 0);
    vol = MAX(vol, -999);
    if (vol == hn->vol) {
        return;
    }
    hn->vol = vol;
    vc = hn->vc;
    for (i = 0; i < hn->nch; i++) {
        fn_803CDB50();
        if (vc[i] != 0) {
            fn_8038A358(vc[i], vol);
        }
        fn_803CDB30();
    }
"""
BODIES = {"fn_803CDC54": V}
