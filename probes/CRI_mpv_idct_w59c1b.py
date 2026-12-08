# Wave 59 C1: fn_803DF3A0 with each motion-compensation call set up by a static inline function
# (its parameters are inline locals, numbered above the declared ones; under opt_propagation off
# the argument copies stay coalesced neighbours).  Not tried in waves 47-58.  Measured: cur 39,
# inlA 73, inlB 65, inlC 65 rows; one inline cannot give both retail's chroma src + (sC + hc) and
# luma sY + (hy + src) association, so no shared helper fits (the instructions already differ).
_t = open("src/CRI/mpv_idct.c", encoding="utf-8").read().replace("\r\n", "\n")
CALLS = """    mc->stride = sC;
    mc->coef = coef;
    src0 = ref->u + offC;
    mc->src = src0;
    mc->src2 = src0 + sC + hc;
    funcC(mc);
    mc->coef = coef + 0x20;
    src1 = ref->v + offC;
    mc->src = src1;
    mc->src2 = src1 + sC + hc;
    funcC(mc);
    mc->stride = sY;
    mc->coef = coef + 0x40;
    src2 = ref->y + offY;
    mc->src = src2;
    mc->src2 = src2 + (sY + hy);
    funcY(mc);
"""
assert CALLS in _t
ANCHOR = "#pragma opt_propagation off\n#pragma opt_lifetimes off\nvoid fn_803DF3A0("
INL_A = """static inline void MpvMcCall(MpvMcArgs *mc, s16 *coef, u8 *src, s32 d, void (*func)(MpvMcArgs *mc)) {
    mc->coef = coef;
    mc->src = src;
    mc->src2 = src + d;
    func(mc);
}

"""
INL_B = """static inline void MpvMcCall(MpvMcArgs *mc, s16 *coef, u8 *src, s32 s, s32 h, void (*func)(MpvMcArgs *mc)) {
    mc->coef = coef;
    mc->src = src;
    mc->src2 = src + s + h;
    func(mc);
}

"""
INL_C = """static inline void MpvMcCall(MpvMcArgs *mc, s16 *coef, u8 *plane, s32 off, s32 s, s32 h, void (*func)(MpvMcArgs *mc)) {
    u8 *src = plane + off;
    mc->coef = coef;
    mc->src = src;
    mc->src2 = src + s + h;
    func(mc);
}

"""
A = """    mc->stride = sC;
    MpvMcCall(mc, coef, ref->u + offC, sC + hc, funcC);
    MpvMcCall(mc, coef + 0x20, ref->v + offC, sC + hc, funcC);
    mc->stride = sY;
    MpvMcCall(mc, coef + 0x40, ref->y + offY, sY + hy, funcY);
"""
B = """    mc->stride = sC;
    MpvMcCall(mc, coef, ref->u + offC, sC, hc, funcC);
    MpvMcCall(mc, coef + 0x20, ref->v + offC, sC, hc, funcC);
    mc->stride = sY;
    MpvMcCall(mc, coef + 0x40, ref->y + offY, sY, hy, funcY);
"""
C = """    mc->stride = sC;
    MpvMcCall(mc, coef, ref->u, offC, sC, hc, funcC);
    MpvMcCall(mc, coef + 0x20, ref->v, offC, sC, hc, funcC);
    mc->stride = sY;
    MpvMcCall(mc, coef + 0x40, ref->y, offY, sY, hy, funcY);
"""
def v(inl, body):
    return [(CALLS, body), (ANCHOR, inl + ANCHOR)]
REPL = {"cur": [], "inlA": v(INL_A, A), "inlB": v(INL_B, B), "inlC": v(INL_C, C)}
SCORE = ["fn_803DF3A0"]
