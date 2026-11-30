ALTS = {}
ALTS["f4"] = ("""    n = (len < ck.len) ? len : ck.len;
    n = (n < 0x19000) ? n : 0x19000;
    fn_803D35D4(ck.data, buf, n);""", [
"""    dst = ck.data;
    n = (len < ck.len) ? len : ck.len;
    n = (n < 0x19000) ? n : 0x19000;
    fn_803D35D4(dst, buf, n);""",
"""    n = (len < ck.len) ? len : ck.len;
    dst = ck.data;
    n = (n < 0x19000) ? n : 0x19000;
    fn_803D35D4(dst, buf, n);""",
"""    fn_803D35D4(ck.data, buf, n = MIN(MIN(len, ck.len), 0x19000));""",
"""    n = MIN(len, ck.len);
    n = MIN(n, 0x19000);
    fn_803D35D4(ck.data, buf, n);""",
"""    n = MIN(MIN(len, ck.len), 0x19000);
    fn_803D35D4(ck.data, buf, n);""",
])
ALTS["f4d"] = ("""    SfdChunk rest;
    s32 n;
    sj->vt""", ["""    SfdChunk rest;
    s32 n;
    u8 *dst;
    sj->vt""", """    SfdChunk rest;
    u8 *dst;
    s32 n;
    sj->vt"""])
