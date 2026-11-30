ALTS = {}
ALTS["sup"] = ("""    SfdAdxWork *work = hn->work;
    SfdSjInfo info;
    s32 n;
    s32 err;
    s32 ret;
    err = fn_803EF8B8(hn, hn->x200c, &info);
    if (err != 0) {
        return err;
    }
    *len = info.c1.len;
    work->read(hn, info.c1.data, info.c1.len, &n);
    ret = fn_803EF558(hn, hn->x200c, n);
    err = 0;
    if (ret != 0) {
        err = ret;
    }
    if (err != 0) {
        return err;
    }
    SfdAdxCount(hn);
    return err;""", [
"""    SfdAdxWork *work = hn->work;
    SfdSjInfo info;
    s32 n;
    s32 err;
    s32 ret;
    err = fn_803EF8B8(hn, hn->x200c, &info);
    if (err != 0) {
        return err;
    }
    *len = info.c1.len;
    work->read(hn, info.c1.data, info.c1.len, &n);
    ret = fn_803EF558(hn, hn->x200c, n);
    err = 0;
    if (ret != 0) {
        err = ret;
    }
    if (err != 0) {
        return err;
    }
    SfdAdxCount(hn);
    return 0;""",
"""    SfdAdxWork *work = hn->work;
    SfdSjInfo info;
    s32 n;
    s32 err;
    err = fn_803EF8B8(hn, hn->x200c, &info);
    if (err != 0) {
        return err;
    }
    *len = info.c1.len;
    work->read(hn, info.c1.data, info.c1.len, &n);
    err = SfdAdxPut(hn, n);
    if (err != 0) {
        return err;
    }
    SfdAdxCount(hn);
    return 0;""",
"""    SfdAdxWork *work = hn->work;
    SfdSjInfo info;
    s32 n;
    s32 err;
    err = fn_803EF8B8(hn, hn->x200c, &info);
    if (err != 0) {
        return err;
    }
    *len = info.c1.len;
    work->read(hn, info.c1.data, info.c1.len, &n);
    err = SfdAdxPut(hn, n);
    if (err != 0) {
        return err;
    }
    SfdAdxCount(hn);
    return err;""",
"""    SfdAdxWork *work = hn->work;
    SfdSjInfo info;
    s32 n;
    s32 err;
    s32 ret;
    err = fn_803EF8B8(hn, hn->x200c, &info);
    if (err == 0) {
        *len = info.c1.len;
        work->read(hn, info.c1.data, info.c1.len, &n);
        ret = fn_803EF558(hn, hn->x200c, n);
        err = 0;
        if (ret != 0) {
            err = ret;
        }
        if (err == 0) {
            SfdAdxCount(hn);
        }
    }
    return err;""",
"""    SfdAdxWork *work = hn->work;
    SfdSjInfo info;
    s32 n;
    s32 err;
    err = fn_803EF8B8(hn, hn->x200c, &info);
    if (err != 0) {
        return err;
    }
    *len = info.c1.len;
    work->read(hn, info.c1.data, info.c1.len, &n);
    if ((err = SfdAdxPut(hn, n)) != 0) {
        return err;
    }
    SfdAdxCount(hn);
    return 0;""",
])
