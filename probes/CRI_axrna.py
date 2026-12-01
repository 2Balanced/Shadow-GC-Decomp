SYMBOLS = {"fn_803CDBA0": "void fn_803CDBA0(AxrnaHn *hn, int ch, int pan) {",
           "fn_803CDC54": "void fn_803CDC54(AxrnaHn *hn, int vol) {"}
P = {}
P["nest"] = """
    if (hn != 0 && ch < hn->nch) {
        pan = MIN(pan, 15);
        pan = MAX(pan, -15);
        if (pan != hn->pan[ch]) {
            hn->pan[ch] = pan;
            fn_803CDB50();
            if (hn->vc[ch] != 0) {
                fn_8038A380(hn->vc[ch], axrna_pan_tbl[pan + 15]);
            }
            fn_803CDB30();
        }
    }
"""
P["split"] = """
    if (hn == 0) {
        return;
    }
    if (ch >= hn->nch) {
        return;
    }
    pan = MIN(pan, 15);
    pan = MAX(pan, -15);
    if (pan == hn->pan[ch]) {
        return;
    }
    hn->pan[ch] = pan;
    fn_803CDB50();
    if (hn->vc[ch] != 0) {
        fn_8038A380(hn->vc[ch], axrna_pan_tbl[pan + 15]);
    }
    fn_803CDB30();
"""
P["nest2"] = """
    if (hn != 0 && ch < hn->nch) {
        int p = MIN(pan, 15);
        p = MAX(p, -15);
        if (p != hn->pan[ch]) {
            hn->pan[ch] = p;
            fn_803CDB50();
            if (hn->vc[ch] != 0) {
                fn_8038A380(hn->vc[ch], axrna_pan_tbl[p + 15]);
            }
            fn_803CDB30();
        }
    }
"""
V = {}
LOOP = """    hn->vol = %s;
    for (i = 0; i < hn->nch; i++) {
        fn_803CDB50();
        if (hn->vc[i] != 0) {
            fn_8038A358(hn->vc[i], %s);
        }
        fn_803CDB30();
    }
"""
V["local"] = """    int i;
    int v;
    if (hn == 0) {
        return;
    }
    v = MIN(vol, 0);
    v = MAX(v, -999);
    if (v == hn->vol) {
        return;
    }
""" + LOOP % ("v", "v")
V["local2"] = """    int v;
    int i;
    if (hn == 0) {
        return;
    }
    v = MIN(vol, 0);
    v = MAX(v, -999);
    if (v == hn->vol) {
        return;
    }
""" + LOOP % ("v", "v")
V["nest"] = """    int i;
    if (hn != 0) {
        vol = MIN(vol, 0);
        vol = MAX(vol, -999);
        if (vol != hn->vol) {
            hn->vol = vol;
            for (i = 0; i < hn->nch; i++) {
                fn_803CDB50();
                if (hn->vc[i] != 0) {
                    fn_8038A358(hn->vc[i], vol);
                }
                fn_803CDB30();
            }
        }
    }
"""
V["reload"] = """    int i;
    if (hn == 0) {
        return;
    }
    vol = MIN(vol, 0);
    vol = MAX(vol, -999);
    if (vol == hn->vol) {
        return;
    }
""" + LOOP % ("vol", "hn->vol")
BODIES = {"fn_803CDBA0": P, "fn_803CDC54": V}
