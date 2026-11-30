ALTS = {
"pause": ("""    void *tst = hn->tst;
    void *adxt = hn->work->adxt;
    SfdAdxWork *work = hn->work;
    work->play = 0;""", [
"""    void *tst = hn->tst;
    SfdAdxWork *work = hn->work;
    void *adxt = work->adxt;
    work->play = 0;""",
"""    void *tst = hn->tst;
    SfdAdxWork *work;
    void *adxt;
    work = hn->work;
    adxt = work->adxt;
    work->play = 0;""",
"""    void *tst = hn->tst;
    void *adxt;
    SfdAdxWork *work;
    work = hn->work;
    adxt = work->adxt;
    work->play = 0;""",
"""    void *tst = hn->tst;
    void *adxt = hn->work->adxt;
    hn->work->play = 0;""",
"""    void *tst = hn->tst;
    void *adxt = hn->work->adxt;
    SfdAdxWork *work = hn->work;
    hn->work->play = 0;""",
"""    void *tst = hn->tst;
    void *adxt;
    adxt = hn->work->adxt;
    hn->work->play = 0;""",
"""    void *tst = hn->tst;
    SfdAdxWork *work = hn->work;
    void *adxt = hn->work->adxt;
    work->play = 0;""",
]),
}
ALTS["tcmp"] = ("""        if (work->time < (s32)p2.a) {
            work->time = p2.a;
            work->unit = p2.b;
        }""", [
"""        t0 = p2.a;
        t1 = p2.b;
        if (work->time < t0) {
            work->time = t0;
            work->unit = t1;
        }""",
"""        t0 = p2.a;
        t1 = p2.b;
        if (t0 > work->time) {
            work->time = t0;
            work->unit = t1;
        }""",
"""        if ((s32)p2.a > work->time) {
            work->time = p2.a;
            work->unit = p2.b;
        }""",
])
ALTS["tdecl"] = ("""    SfdAdxPair p0;
    tst = hn->tst;""", ["""    SfdAdxPair p0;
    s32 t0;
    s32 t1;
    tst = hn->tst;""", """    SfdAdxPair p0;
    s32 t1;
    s32 t0;
    tst = hn->tst;"""])
ALTS["play"] = ("""    hn->work->play = 1;
    fn_803C1174(hn->work->adxt, 1);
    fn_803FF608(hn->tst, 1);""", ["""    SfdAdxPlay(hn);"""])
ALTS["mk"] = ("""    if (fn_803F9BE0() != 1) {
        adxt = fn_803C2CE4(work->cprm.nch, work->cprm.work, work->cprm.worksize);
    } else {
        adxt = lbl_805CABA8.adxt;
    }
    if (adxt == NULL) {
        adxt = NULL;
    } else {
        fn_803C1438(adxt, 0);
        fn_803C47E4(adxt, 1);
    }""", ["""    adxt = SfdAdxCreate(work);"""])
ALTS["sj"] = ("""    sj = fn_803CA96C(work->cprm.sjbuf, work->cprm.sjsize, work->cprm.x04);""", ["""    sj = SfdAdxCreateSj(work);"""])
ALTS["cb"] = ("""    hn->cb = &hn->cbtab;
    hn->cbtab.x00 = ((SfdAdxt *)adxt)->x0c;
    hn->cbtab.fn[0] = fn_803EEB38;
    hn->cbtab.fn[1] = fn_803EEB10;
    hn->cbtab.fn[2] = fn_803EEAE8;
    hn->cbtab.fn[3] = fn_803EEAC0;
    hn->cbtab.fn[4] = fn_803EEA04;
    fn_803C20F0""", ["""    SfdAdxSetCb(hn, adxt);
    fn_803C20F0""", """    {
        SfdAdxCb *cb = &hn->cbtab;
        hn->cb = cb;
        cb->x00 = ((SfdAdxt *)adxt)->x0c;
        cb->fn[0] = fn_803EEB38;
        cb->fn[1] = fn_803EEB10;
        cb->fn[2] = fn_803EEAE8;
        cb->fn[3] = fn_803EEAC0;
        cb->fn[4] = fn_803EEA04;
    }
    fn_803C20F0"""])
ALTS["set"] = ("""    work->adxt = adxt;
    work->sj = sj;
    hn->cb""", ["""    SfdAdxSetHn(work, adxt, sj);
    hn->cb"""])
ALTS["dcl"] = ("""    SfdAdxWork *work;
    void *adxt;
    SfdSj *sj;
    s32 err;
    if (fn_803FC0D8(hn, 6) == 0) {""", ["""    void *adxt;
    SfdAdxWork *work;
    SfdSj *sj;
    s32 err;
    if (fn_803FC0D8(hn, 6) == 0) {""", """    SfdSj *sj;
    SfdAdxWork *work;
    void *adxt;
    s32 err;
    if (fn_803FC0D8(hn, 6) == 0) {""", """    s32 err;
    SfdAdxWork *work;
    void *adxt;
    SfdSj *sj;
    if (fn_803FC0D8(hn, 6) == 0) {"""])
ALTS["sjmv"] = ("""    work->adxt = adxt;
    work->sj = sj;
    hn->cb = &hn->cbtab;
    hn->cbtab.x00 = ((SfdAdxt *)adxt)->x0c;
    hn->cbtab.fn[0] = fn_803EEB38;
    hn->cbtab.fn[1] = fn_803EEB10;
    hn->cbtab.fn[2] = fn_803EEAE8;
    hn->cbtab.fn[3] = fn_803EEAC0;
    hn->cbtab.fn[4] = fn_803EEA04;
""", ["""    work->adxt = adxt;
    hn->cb = &hn->cbtab;
    hn->cbtab.x00 = ((SfdAdxt *)adxt)->x0c;
    hn->cbtab.fn[0] = fn_803EEB38;
    hn->cbtab.fn[1] = fn_803EEB10;
    hn->cbtab.fn[2] = fn_803EEAE8;
    hn->cbtab.fn[3] = fn_803EEAC0;
    hn->cbtab.fn[4] = fn_803EEA04;
    work->sj = sj;
""", """    work->adxt = adxt;
    hn->cb = &hn->cbtab;
    work->sj = sj;
    hn->cbtab.x00 = ((SfdAdxt *)adxt)->x0c;
    hn->cbtab.fn[0] = fn_803EEB38;
    hn->cbtab.fn[1] = fn_803EEB10;
    hn->cbtab.fn[2] = fn_803EEAE8;
    hn->cbtab.fn[3] = fn_803EEAC0;
    hn->cbtab.fn[4] = fn_803EEA04;
""", """    work->adxt = adxt;
    hn->cbtab.x00 = ((SfdAdxt *)adxt)->x0c;
    hn->cbtab.fn[0] = fn_803EEB38;
    hn->cbtab.fn[1] = fn_803EEB10;
    hn->cbtab.fn[2] = fn_803EEAE8;
    hn->cbtab.fn[3] = fn_803EEAC0;
    hn->cbtab.fn[4] = fn_803EEA04;
    work->sj = sj;
    hn->cb = &hn->cbtab;
""", """    hn->cb = &hn->cbtab;
    hn->cbtab.x00 = ((SfdAdxt *)adxt)->x0c;
    hn->cbtab.fn[0] = fn_803EEB38;
    hn->cbtab.fn[1] = fn_803EEB10;
    hn->cbtab.fn[2] = fn_803EEAE8;
    hn->cbtab.fn[3] = fn_803EEAC0;
    hn->cbtab.fn[4] = fn_803EEA04;
    work->adxt = adxt;
    work->sj = sj;
"""])
ALTS["d0loop"] = ("""    for (i = 0; i < len - 18; i += 18) {""", ["""    len -= 18;
    for (i = 0; i < len; i += 18) {""", """    for (i = 0, len -= 18; i < len; i += 18) {"""])
ALTS["d0info"] = ("""    ai = SfdAdxGetInfo(hn);
    if (ai == NULL) {
        err = -1;
    } else {
        nch = ai->nch;
        err = 0;
    }
    if (err == 0) {""", ["""    if (SfdAdxGetNch(hn, &nch) == 0) {""", """    err = SfdAdxGetNch(hn, &nch);
    if (err == 0) {"""])
ALTS["d0buf"] = ("""        buf += 18;
    }
    *out = i;""", ["""        buf += 18;
    }
    *out = i;""" ])
ALTS["e0init"] = ("""        found = 0;
        best = NULL;
        end = buf + len;
        bestp = NULL;
        for (p = buf;""", ["""        found = 0;
        best = 0;
        end = buf + len;
        bestp = 0;
        for (p = buf;""", """        bestp = best = (u8 *)(found = 0);
        end = buf + len;
        for (p = buf;""", """        found = 0;
        p = buf;
        best = (u8 *)found;
        end = buf + len;
        bestp = (u8 *)found;
        for (;""", """        found = 0;
        best = NULL;
        bestp = NULL;
        end = buf + len;
        for (p = buf;""", """        end = buf + len;
        found = 0;
        best = NULL;
        bestp = NULL;
        for (p = buf;"""])
ALTS["vol"] = ("""        db = 1731.234f * ((float)log((float)vol) - 6.9077554f);
        a = (s32)(0.01f * db);
        b = (s32)db - a * 100;""", [
"""        db = (float)log((float)vol);
        db = 1731.234f * (db - 6.9077554f);
        a = (s32)(0.01f * db);
        b = (s32)db - a * 100;""",
"""        db = ((float)log((float)vol) - 6.9077554f) * 1731.234f;
        a = (s32)(0.01f * db);
        b = (s32)db - a * 100;""",
"""        db = 1731.234f * ((float)log((float)vol) - 6.9077554f);
        a = (s32)(db * 0.01f);
        b = (s32)db - a * 100;""",
"""        db = 1731.234f * (float)(log((float)vol) - 6.9077554f);
        a = (s32)(0.01f * db);
        b = (s32)db - a * 100;""",
"""        db = 1731.234f * ((float)log(vol) - 6.9077554f);
        a = (s32)(0.01f * db);
        b = (s32)db - a * 100;""",
"""        float k = 1731.234f;
        db = k * ((float)log((float)vol) - 6.9077554f);
        a = (s32)(0.01f * db);
        b = (s32)db - a * 100;""",
"""        db = 1731.234f * ((float)log((float)vol) - 6.9077554f);
        b = (s32)db;
        a = (s32)(0.01f * db);
        b = b - a * 100;""",
])
