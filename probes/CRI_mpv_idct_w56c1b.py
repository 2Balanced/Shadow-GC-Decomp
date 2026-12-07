# Wave 56 (agent C1), fn_803DF3A0 under opt_common_subs off: natural shapes.
exec(open("probes/CRI_mpv_idct_w56c1a.py", encoding="utf-8").read())
REPL = {"cur": []}
_DECLN = """    s32 row;
    s32 col;
    s32 set;
    s32 x;
    s32 y;
    s32 cx;
    s32 cy;
    u8 *src;
    SC sC;
    SY sY;
    s32 offC;
    s32 offY;
    MpvMcArgs *mc;
    void (*funcC)(MpvMcArgs *mc);
    void (*funcY)(MpvMcArgs *mc);
    s32 hy;
    s32 hc;
"""
_MIDS = {
 "m0": """    x = mv->x;
    y = mv->y;
    hy = x & 1;
    hy &= set;
    offY = (x >> 1) + (y >> 1) * sY;
    cx = x / 2;
    offC = cx >> 1;
    cy = y / 2;
    funcY = (void (*)(MpvMcArgs *))lbl_805CA920[set][y & 1][x & 1];
    offC += (cy >> 1) * sC;
    hc = cx & 1;
    offC += pos->offC;
    funcC = (void (*)(MpvMcArgs *))lbl_805CA940[set][cy & 1][cx & 1];
    hc &= set;
    offY += pos->offY;
""",
 "m1": """    x = mv->x;
    y = mv->y;
    hy = (x & 1) & set;
    offY = ((x >> 1) + (y >> 1) * sY) + pos->offY;
    cx = x / 2;
    cy = y / 2;
    hc = (cx & 1) & set;
    offC = ((cx >> 1) + (cy >> 1) * sC) + pos->offC;
    funcY = (void (*)(MpvMcArgs *))lbl_805CA920[set][y & 1][x & 1];
    funcC = (void (*)(MpvMcArgs *))lbl_805CA940[set][cy & 1][cx & 1];
""",
 "m2": """    x = mv->x;
    y = mv->y;
    offY = pos->offY + ((x >> 1) + (y >> 1) * sY);
    cx = x / 2;
    cy = y / 2;
    offC = pos->offC + ((cx >> 1) + (cy >> 1) * sC);
    funcY = (void (*)(MpvMcArgs *))lbl_805CA920[set][y & 1][x & 1];
    funcC = (void (*)(MpvMcArgs *))lbl_805CA940[set][cy & 1][cx & 1];
    hy = (x & 1) & set;
    hc = (cx & 1) & set;
""",
 "m3": """    x = mv->x;
    y = mv->y;
    offY = (x >> 1) + (y >> 1) * sY;
    cx = x / 2;
    offC = cx >> 1;
    cy = y / 2;
    offC += (cy >> 1) * sC;
    offY = pos->offY + offY;
    offC = pos->offC + offC;
    funcY = (void (*)(MpvMcArgs *))lbl_805CA920[set][y & 1][x & 1];
    funcC = (void (*)(MpvMcArgs *))lbl_805CA940[set][cy & 1][cx & 1];
    hy = (x & 1) & set;
    hc = (cx & 1) & set;
""",
}
_CALLS = {
 "n": _CALLS_NAT,
 "m": _CALLS_NAT.replace("mc->src2 = src + (sC + hc);", "mc->src2 = mc->src + (mc->stride + hc);"),
}
for _st in (("i", "s32", "s32"), ("h", "s16", "s32"), ("hh", "s16", "s16")):
    for _mn, _mv in _MIDS.items():
        for _cn, _cv in _CALLS.items():
            _d = _DECLN.replace("SC sC", _st[1] + " sC").replace("SY sY", _st[2] + " sY")
            REPL["%s_%s_%s" % (_st[0], _mn, _cn)] = V(_PCS, _d, _TOP + _mv + _cv, _RCS)
