# Wave 56 (agent C1), fn_803DF3A0: whole-function variants.
_t = open("src/CRI/mpv_idct.c", encoding="utf-8").read()
_a = _t.index("#pragma opt_propagation off\n#pragma opt_lifetimes off\nvoid fn_803DF3A0(")  # wave 56 source; measured against wave 55 (see w56c1d)
_b = _t.index("#pragma opt_lifetimes reset\n", _a) + len("#pragma opt_lifetimes reset\n")
_CUR = _t[_a:_b]
_HEAD = "void fn_803DF3A0(MpvHandle *h, s16 *coef, MpvMbPos *pos, MpvPlanes *ref, MpvMotion *mv) {\n"

def V(pre, decls, body, post=""):
    return [(_CUR, pre + _HEAD + decls + "\n" + body + "}\n" + post)]

_DECL = """    s32 row;
    s32 col;
    s32 set;
    s32 x;
    s32 y;
    s32 cx;
    s32 cy;
    u8 *src;
    s32 sC;
    s32 sY;
    s32 offC;
    s32 offY;
    MpvMcArgs *mc;
    void (*funcC)(MpvMcArgs *mc);
    void (*funcY)(MpvMcArgs *mc);
    s32 hy;
    s32 hc;
"""
_TOP = """    mc = &h->sub078.mc;
    row = h->mbRow;
    sC = ref->strideC;
    col = h->mbCol;
    set = h->params[3];
    sY = ref->strideY;
    pos->offC = (col << 3) + (row << 3) * sC;
    pos->offY = (col << 4) + (row << 4) * ref->strideY;
"""
_MID_CUR = """    x = mv->x;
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
"""
_CALLS_CUR = """    mc->stride = sC;
    mc->coef = coef;
    src = ref->u + offC;
    mc->src = src;
    {
        s32 d = sC + hc;
        mc->src2 = src + d;
    }
    funcC(mc);
    mc->coef = coef + 0x20;
    src = ref->v + offC;
    mc->src = src;
    {
        s32 d = sC;
        d += hc;
        mc->src2 = src + d;
    }
    funcC(mc);
    mc->stride = sY;
    mc->coef = coef + 0x40;
    src = ref->y + offY;
    mc->src = src;
    {
        s32 t = hy + (s32)src;
        mc->src2 = (u8 *)(sY + t);
    }
    funcY(mc);
"""
_PDA = "#pragma opt_dead_assignments off\n"
_RDA = "#pragma opt_dead_assignments reset\n"
REPL = {
 "cur": [],
 "same": V(_PDA, _DECL, _TOP + _MID_CUR + _CALLS_CUR, _RDA),
 "noda": V("", _DECL, _TOP + _MID_CUR + _CALLS_CUR, ""),
}
SCORE = ["fn_803DF3A0"]
_MID_T3 = """    x = mv->x;
    y = mv->y;
    hy = x & 1;
    hy &= set;
    offY = (x >> 1) + (y >> 1) * sY;
    cx = x / 2;
    t = cx >> 1;
    cy = y / 2;
    offC = t + (cy >> 1) * sC;
    funcY = (void (*)(MpvMcArgs *))lbl_805CA920[set][y & 1][x & 1];
    hc = cx & 1;
    funcC = (void (*)(MpvMcArgs *))lbl_805CA940[set][cy & 1][cx & 1];
    hc &= set;
    offY = pos->offY + offY;
    offC = pos->offC + offC;
"""
_CALLS_3S = """    mc->stride = sC;
    mc->coef = coef;
    src0 = ref->u + offC;
    mc->src = src0;
    {
        s32 d = sC + hc;
        mc->src2 = src0 + d;
    }
    funcC(mc);
    mc->coef = coef + 0x20;
    src1 = ref->v + offC;
    mc->src = src1;
    {
        s32 d = sC;
        d += hc;
        mc->src2 = src1 + d;
    }
    funcC(mc);
    mc->stride = sY;
    mc->coef = coef + 0x40;
    src2 = ref->y + offY;
    mc->src = src2;
    {
        s32 t = hy + (s32)src2;
        mc->src2 = (u8 *)(sY + t);
    }
    funcY(mc);
"""
_D3 = _DECL.replace("    u8 *src;\n", "    u8 *src0;\n    u8 *src1;\n    u8 *src2;\n") + "    s32 t;\n"
_P3 = "#pragma opt_dead_assignments off\n#pragma opt_propagation off\n#pragma opt_lifetimes off\n"
_R3 = "#pragma opt_dead_assignments reset\n#pragma opt_propagation reset\n#pragma opt_lifetimes reset\n"
REPL["t3"] = V(_P3, _DECL + "    s32 t;\n", _TOP + _MID_T3 + _CALLS_CUR, _R3)
REPL["t3s"] = V(_P3, _D3, _TOP + _MID_T3 + _CALLS_3S, _R3)
_TOPS = {
 "t0": _TOP,
 "t1": """    mc = &h->sub078.mc;
    sC = ref->strideC;
    set = h->params[3];
    sY = ref->strideY;
    pos->offC = (h->mbCol << 3) + (h->mbRow << 3) * sC;
    pos->offY = (h->mbCol << 4) + (h->mbRow << 4) * ref->strideY;
""",
 "t2": """    mc = &h->sub078.mc;
    row = h->mbRow;
    col = h->mbCol;
    sC = ref->strideC;
    sY = ref->strideY;
    set = h->params[3];
    pos->offC = (col << 3) + (row << 3) * sC;
    pos->offY = (col << 4) + (row << 4) * ref->strideY;
""",
 "t3": """    row = h->mbRow;
    col = h->mbCol;
    pos->offC = (col << 3) + (row << 3) * ref->strideC;
    pos->offY = (col << 4) + (row << 4) * ref->strideY;
    mc = &h->sub078.mc;
    sC = ref->strideC;
    sY = ref->strideY;
    set = h->params[3];
""",
 "t4": """    pos->offC = (h->mbCol << 3) + (h->mbRow << 3) * ref->strideC;
    pos->offY = (h->mbCol << 4) + (h->mbRow << 4) * ref->strideY;
    mc = &h->sub078.mc;
    sC = ref->strideC;
    sY = ref->strideY;
    set = h->params[3];
""",
}
_DECLS = {
 "d0": _DECL,
 "d1": _DECL.replace("    s32 row;\n    s32 col;\n", "    s32 col;\n    s32 row;\n"),
}
for _tn, _tv in _TOPS.items():
    for _dn, _dv in _DECLS.items():
        REPL["c_%s%s" % (_tn, _dn)] = V(_PDA, _dv, _tv + _MID_CUR + _CALLS_CUR, _RDA)
        REPL["s_%s%s" % (_tn, _dn)] = V(_P3, _dv.replace("    u8 *src;\n", "    u8 *src0;\n    u8 *src1;\n    u8 *src2;\n") + "    s32 t;\n", _tv + _MID_T3 + _CALLS_3S, _R3)
for _lv in ("1", "2", "3"):
    REPL["ol" + _lv] = V("#pragma optimization_level " + _lv + "\n" + _PDA, _DECL, _TOP + _MID_CUR + _CALLS_CUR, _RDA + "#pragma optimization_level reset\n")
REPL["osz"] = V("#pragma optimize_for_size on\n" + _PDA, _DECL, _TOP + _MID_CUR + _CALLS_CUR, _RDA + "#pragma optimize_for_size reset\n")
REPL["sch1"] = V("#pragma scheduling once\n" + _PDA, _DECL, _TOP + _MID_CUR + _CALLS_CUR, _RDA + "#pragma scheduling reset\n")
REPL["pp"] = V("#pragma peephole off\n" + _PDA, _DECL, _TOP + _MID_CUR + _CALLS_CUR, _RDA + "#pragma peephole reset\n")
REPL["s_osz"] = V("#pragma optimize_for_size on\n" + _P3, _D3, _TOP + _MID_T3 + _CALLS_3S, _R3 + "#pragma optimize_for_size reset\n")
_PCS = "#pragma opt_common_subs off\n"
_RCS = "#pragma opt_common_subs reset\n"
REPL["cs_cur"] = V(_PCS + _PDA, _DECL, _TOP + _MID_CUR + _CALLS_CUR, _RDA + _RCS)
REPL["cs_s"] = V(_PCS + _P3, _D3, _TOP + _MID_T3 + _CALLS_3S, _R3 + _RCS)
_CALLS_NAT = """    mc->stride = sC;
    mc->coef = coef;
    src = ref->u + offC;
    mc->src = src;
    mc->src2 = src + (sC + hc);
    funcC(mc);
    mc->coef = coef + 0x20;
    src = ref->v + offC;
    mc->src = src;
    mc->src2 = src + (sC + hc);
    funcC(mc);
    mc->stride = sY;
    mc->coef = coef + 0x40;
    src = ref->y + offY;
    mc->src = src;
    mc->src2 = src + (sY + hy);
    funcY(mc);
"""
REPL["cs_nat"] = V(_PCS + _PDA, _DECL, _TOP + _MID_CUR + _CALLS_NAT, _RDA + _RCS)
REPL["cs_nat2"] = V(_PCS, _DECL, _TOP + _MID_CUR + _CALLS_NAT, _RCS)
REPL["cs_nat3"] = V(_PCS + _P3, _DECL + "    s32 t;\n", _TOP + _MID_T3 + _CALLS_NAT, _R3 + _RCS)
