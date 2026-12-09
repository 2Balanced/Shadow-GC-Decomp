# Wave 60 C1: fn_803DF3A0 MATCHED (39 rows -> 0) by giving its values retail's numbering.
# Found with the build-local pipeline model (build/t: sim.py simulates the first scheduling pass
# exactly, pipe4.py numbers the values for a statement order and declaration, fast.py colours the
# interference graph): with the n1 statement shape the first-pass order is already retail's and
# only the node numbering differs.  Searching statement orders, declaration orders and four source
# forms that renumber single values gave 0 colours off, then 0 rows on the first compile (A2):
#   c8 = col << 3 (a declared local, as in fn_803DF8FC) and pY = pos->offY (the reload as a local)
#   move two back-end temporaries into the declared band; cx >> 1 written inline in the chroma
#   offset is a temporary numbered after the luma table index; y / 2 written twice (the chroma
#   offset and the chroma table row) is a common subexpression numbered right after set << 4; the
#   luma table is read before x / 2 so its row index is numbered before x / 2's temporaries.
# Variants are whole function texts (n1 = build/pprobe/n1 of W60C1a, the 40-row shape, is the base
# of the numbering experiments).  Measured rows / colours off retail in the notes at the end.
_t = open("src/CRI/mpv_idct.c", encoding="utf-8").read().replace("\r\n", "\n")
_a = _t.index("#pragma opt_propagation off\n#pragma opt_lifetimes off\nvoid fn_803DF3A0(")
_b = _t.index("#pragma opt_lifetimes reset\n", _a) + len("#pragma opt_lifetimes reset\n")
CUR = _t[_a:_b]
SCORE = ["fn_803DF3A0"]
_F = {}
_F["w59"] = """#pragma opt_propagation off
#pragma opt_lifetimes off
void fn_803DF3A0(MpvHandle *h, s16 *coef, MpvMbPos *pos, MpvPlanes *ref, MpvMotion *mv) {
    s32 t;
    s32 col;
    s32 set;
    s32 x;
    s32 y;
    s32 cx;
    s32 cy;
    u8 *src0;
    u8 *src1;
    u8 *src2;
    s32 sC;
    s32 sY;
    s32 offC;
    s32 offY;
    MpvMcArgs *mc;
    void (*funcC)(MpvMcArgs *mc);
    void (*funcY)(MpvMcArgs *mc);
    s32 hy;
    s32 hc;
    s32 row;

    mc = &h->sub078.mc;
    row = h->mbRow;
    sC = ref->strideC;
    col = h->mbCol;
    set = h->params[3];
    sY = ref->strideY;
    pos->offC = (col << 3) + (row << 3) * sC;
    pos->offY = (col << 4) + (row << 4) * ref->strideY;
    x = mv->x;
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
    hc &= set;
    offY = pos->offY + offY;
    funcC = (void (*)(MpvMcArgs *))lbl_805CA940[set][cy & 1][cx & 1];
    offC = pos->offC + offC;
    mc->stride = sC;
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
}
#pragma opt_propagation reset
#pragma opt_lifetimes reset
"""
_F["blk_t"] = """#pragma opt_propagation off
#pragma opt_lifetimes off
void fn_803DF3A0(MpvHandle *h, s16 *coef, MpvMbPos *pos, MpvPlanes *ref, MpvMotion *mv) {
    s32 col;
    s32 set;
    s32 x;
    s32 y;
    s32 cx;
    s32 cy;
    u8 *src0;
    u8 *src1;
    u8 *src2;
    s32 sC;
    s32 sY;
    s32 offC;
    s32 offY;
    MpvMcArgs *mc;
    void (*funcC)(MpvMcArgs *mc);
    void (*funcY)(MpvMcArgs *mc);
    s32 hy; /* luma half-pel step (x & 1, masked by set) */
    s32 hc; /* chroma half-pel step */
    s32 row;

    mc = &h->sub078.mc;
    row = h->mbRow;
    sC = ref->strideC;
    col = h->mbCol;
    set = h->params[3];
    sY = ref->strideY;
    pos->offC = (col << 3) + (row << 3) * sC;
    pos->offY = (col << 4) + (row << 4) * ref->strideY;
    x = mv->x;
    y = mv->y;
    hy = x & 1;
    offY = (x >> 1) + (y >> 1) * sY;
    cx = x / 2;
    {
        s32 t = cx >> 1;
        cy = y / 2;
        offC = t + (cy >> 1) * sC;
    }
    offY = pos->offY + offY;
    funcY = (void (*)(MpvMcArgs *))lbl_805CA920[set][y & 1][hy];
    hy &= set;
    hc = cx & 1;
    funcC = (void (*)(MpvMcArgs *))lbl_805CA940[set][cy & 1][hc];
    hc &= set;
    offC = pos->offC + offC;
    mc->stride = sC;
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
}
#pragma opt_propagation reset
#pragma opt_lifetimes reset
"""
_F["c8"] = """#pragma opt_propagation off
#pragma opt_lifetimes off
void fn_803DF3A0(MpvHandle *h, s16 *coef, MpvMbPos *pos, MpvPlanes *ref, MpvMotion *mv) {
    s32 t; /* cx >> 1, the chroma column offset */
    s32 col;
    s32 set;
    s32 x;
    s32 y;
    s32 cx;
    s32 cy;
    u8 *src0;
    u8 *src1;
    u8 *src2;
    s32 sC;
    s32 sY;
    s32 offC;
    s32 offY;
    MpvMcArgs *mc;
    void (*funcC)(MpvMcArgs *mc);
    void (*funcY)(MpvMcArgs *mc);
    s32 hy; /* luma half-pel step (x & 1, masked by set) */
    s32 hc; /* chroma half-pel step */
    s32 row;
    s32 c8;

    mc = &h->sub078.mc;
    row = h->mbRow;
    sC = ref->strideC;
    col = h->mbCol;
    set = h->params[3];
    sY = ref->strideY;
    c8 = col << 3;
    pos->offC = c8 + (row << 3) * sC;
    pos->offY = (col << 4) + (row << 4) * ref->strideY;
    x = mv->x;
    y = mv->y;
    hy = x & 1;
    offY = (x >> 1) + (y >> 1) * sY;
    cx = x / 2;
    t = cx >> 1;
    cy = y / 2;
    offC = t + (cy >> 1) * sC;
    offY = pos->offY + offY;
    funcY = (void (*)(MpvMcArgs *))lbl_805CA920[set][y & 1][hy];
    hy &= set;
    hc = cx & 1;
    funcC = (void (*)(MpvMcArgs *))lbl_805CA940[set][cy & 1][hc];
    hc &= set;
    offC = pos->offC + offC;
    mc->stride = sC;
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
}
#pragma opt_propagation reset
#pragma opt_lifetimes reset
"""
_F["pY"] = """#pragma opt_propagation off
#pragma opt_lifetimes off
void fn_803DF3A0(MpvHandle *h, s16 *coef, MpvMbPos *pos, MpvPlanes *ref, MpvMotion *mv) {
    s32 t; /* cx >> 1, the chroma column offset */
    s32 col;
    s32 pY;
    s32 set;
    s32 x;
    s32 y;
    s32 cx;
    s32 cy;
    u8 *src0;
    u8 *src1;
    u8 *src2;
    s32 sC;
    s32 sY;
    s32 offC;
    s32 offY;
    MpvMcArgs *mc;
    void (*funcC)(MpvMcArgs *mc);
    void (*funcY)(MpvMcArgs *mc);
    s32 hy; /* luma half-pel step (x & 1, masked by set) */
    s32 hc; /* chroma half-pel step */
    s32 row;

    mc = &h->sub078.mc;
    row = h->mbRow;
    sC = ref->strideC;
    col = h->mbCol;
    set = h->params[3];
    sY = ref->strideY;
    pos->offC = (col << 3) + (row << 3) * sC;
    pos->offY = (col << 4) + (row << 4) * ref->strideY;
    x = mv->x;
    y = mv->y;
    hy = x & 1;
    offY = (x >> 1) + (y >> 1) * sY;
    cx = x / 2;
    t = cx >> 1;
    cy = y / 2;
    offC = t + (cy >> 1) * sC;
    pY = pos->offY;
    offY = pY + offY;
    funcY = (void (*)(MpvMcArgs *))lbl_805CA920[set][y & 1][hy];
    hy &= set;
    hc = cx & 1;
    funcC = (void (*)(MpvMcArgs *))lbl_805CA940[set][cy & 1][hc];
    hc &= set;
    offC = pos->offC + offC;
    mc->stride = sC;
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
}
#pragma opt_propagation reset
#pragma opt_lifetimes reset
"""
_F["c8_pY_blk_t"] = """#pragma opt_propagation off
#pragma opt_lifetimes off
void fn_803DF3A0(MpvHandle *h, s16 *coef, MpvMbPos *pos, MpvPlanes *ref, MpvMotion *mv) {
    s32 col;
    s32 pY;
    s32 set;
    s32 x;
    s32 y;
    s32 cx;
    s32 cy;
    u8 *src0;
    u8 *src1;
    u8 *src2;
    s32 sC;
    s32 sY;
    s32 offC;
    s32 offY;
    MpvMcArgs *mc;
    void (*funcC)(MpvMcArgs *mc);
    void (*funcY)(MpvMcArgs *mc);
    s32 hy; /* luma half-pel step (x & 1, masked by set) */
    s32 hc; /* chroma half-pel step */
    s32 row;
    s32 c8;

    mc = &h->sub078.mc;
    row = h->mbRow;
    sC = ref->strideC;
    col = h->mbCol;
    set = h->params[3];
    sY = ref->strideY;
    c8 = col << 3;
    pos->offC = c8 + (row << 3) * sC;
    pos->offY = (col << 4) + (row << 4) * ref->strideY;
    x = mv->x;
    y = mv->y;
    hy = x & 1;
    offY = (x >> 1) + (y >> 1) * sY;
    cx = x / 2;
    {
        s32 t = cx >> 1;
        cy = y / 2;
        offC = t + (cy >> 1) * sC;
    }
    pY = pos->offY;
    offY = pY + offY;
    funcY = (void (*)(MpvMcArgs *))lbl_805CA920[set][y & 1][hy];
    hy &= set;
    hc = cx & 1;
    funcC = (void (*)(MpvMcArgs *))lbl_805CA940[set][cy & 1][hc];
    hc &= set;
    offC = pos->offC + offC;
    mc->stride = sC;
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
}
#pragma opt_propagation reset
#pragma opt_lifetimes reset
"""
_F["lton"] = """#pragma opt_propagation off
void fn_803DF3A0(MpvHandle *h, s16 *coef, MpvMbPos *pos, MpvPlanes *ref, MpvMotion *mv) {
    s32 t; /* cx >> 1, the chroma column offset */
    s32 col;
    s32 set;
    s32 x;
    s32 y;
    s32 cx;
    s32 cy;
    u8 *src0;
    u8 *src1;
    u8 *src2;
    s32 sC;
    s32 sY;
    s32 offC;
    s32 offY;
    MpvMcArgs *mc;
    void (*funcC)(MpvMcArgs *mc);
    void (*funcY)(MpvMcArgs *mc);
    s32 hy; /* luma half-pel step (x & 1, masked by set) */
    s32 hc; /* chroma half-pel step */
    s32 row;

    mc = &h->sub078.mc;
    row = h->mbRow;
    sC = ref->strideC;
    col = h->mbCol;
    set = h->params[3];
    sY = ref->strideY;
    pos->offC = (col << 3) + (row << 3) * sC;
    pos->offY = (col << 4) + (row << 4) * ref->strideY;
    x = mv->x;
    y = mv->y;
    hy = x & 1;
    offY = (x >> 1) + (y >> 1) * sY;
    cx = x / 2;
    t = cx >> 1;
    cy = y / 2;
    offC = t + (cy >> 1) * sC;
    offY = pos->offY + offY;
    funcY = (void (*)(MpvMcArgs *))lbl_805CA920[set][y & 1][hy];
    hy &= set;
    hc = cx & 1;
    funcC = (void (*)(MpvMcArgs *))lbl_805CA940[set][cy & 1][hc];
    hc &= set;
    offC = pos->offC + offC;
    mc->stride = sC;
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
}
#pragma opt_propagation reset
"""
_F["lton_reuse"] = """#pragma opt_propagation off
void fn_803DF3A0(MpvHandle *h, s16 *coef, MpvMbPos *pos, MpvPlanes *ref, MpvMotion *mv) {
    s32 t; /* cx >> 1, the chroma column offset */
    s32 col;
    s32 set;
    s32 x;
    s32 y;
    s32 cx;
    s32 cy;
    u8 *src0;
    u8 *src1;
    u8 *src2;
    s32 sC;
    s32 sY;
    s32 offC;
    s32 offY;
    MpvMcArgs *mc;
    void (*funcC)(MpvMcArgs *mc);
    void (*funcY)(MpvMcArgs *mc);
    s32 hy; /* luma half-pel step (x & 1, masked by set) */
    s32 hc; /* chroma half-pel step */
    s32 row;

    mc = &h->sub078.mc;
    row = h->mbRow;
    sC = ref->strideC;
    col = h->mbCol;
    set = h->params[3];
    sY = ref->strideY;
    pos->offC = (col << 3) + (row << 3) * sC;
    pos->offY = (col << 4) + (row << 4) * ref->strideY;
    x = mv->x;
    y = mv->y;
    hy = x & 1;
    offY = (x >> 1) + (y >> 1) * sY;
    funcY = (void (*)(MpvMcArgs *))lbl_805CA920[set][y & 1][hy];
    hy &= set;
    x = x / 2;
    t = x >> 1;
    y = y / 2;
    offC = t + (y >> 1) * sC;
    offY = pos->offY + offY;
    hc = x & 1;
    funcC = (void (*)(MpvMcArgs *))lbl_805CA940[set][y & 1][hc];
    hc &= set;
    offC = pos->offC + offC;
    mc->stride = sC;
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
}
#pragma opt_propagation reset
"""
_F["ltoff_funcYfirst"] = """#pragma opt_propagation off
#pragma opt_lifetimes off
void fn_803DF3A0(MpvHandle *h, s16 *coef, MpvMbPos *pos, MpvPlanes *ref, MpvMotion *mv) {
    s32 t; /* cx >> 1, the chroma column offset */
    s32 col;
    s32 set;
    s32 x;
    s32 y;
    s32 cx;
    s32 cy;
    u8 *src0;
    u8 *src1;
    u8 *src2;
    s32 sC;
    s32 sY;
    s32 offC;
    s32 offY;
    MpvMcArgs *mc;
    void (*funcC)(MpvMcArgs *mc);
    void (*funcY)(MpvMcArgs *mc);
    s32 hy; /* luma half-pel step (x & 1, masked by set) */
    s32 hc; /* chroma half-pel step */
    s32 row;

    mc = &h->sub078.mc;
    row = h->mbRow;
    sC = ref->strideC;
    col = h->mbCol;
    set = h->params[3];
    sY = ref->strideY;
    pos->offC = (col << 3) + (row << 3) * sC;
    pos->offY = (col << 4) + (row << 4) * ref->strideY;
    x = mv->x;
    y = mv->y;
    hy = x & 1;
    offY = (x >> 1) + (y >> 1) * sY;
    funcY = (void (*)(MpvMcArgs *))lbl_805CA920[set][y & 1][hy];
    hy &= set;
    cx = x / 2;
    t = cx >> 1;
    cy = y / 2;
    offC = t + (cy >> 1) * sC;
    offY = pos->offY + offY;
    hc = cx & 1;
    funcC = (void (*)(MpvMcArgs *))lbl_805CA940[set][cy & 1][hc];
    hc &= set;
    offC = pos->offC + offC;
    mc->stride = sC;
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
}
#pragma opt_propagation reset
#pragma opt_lifetimes reset
"""
_F["A1"] = """#pragma opt_propagation off
#pragma opt_lifetimes off
void fn_803DF3A0(MpvHandle *h, s16 *coef, MpvMbPos *pos, MpvPlanes *ref, MpvMotion *mv) {
    s32 sC;
    s32 row;
    s32 cx;
    u8 *src2;
    s32 sY;
    s32 pY;
    s32 offC;
    s32 offY;
    MpvMcArgs *mc;
    s32 col;
    s32 x;
    u8 *src1;
    s32 y;
    u8 *src0;
    s32 set;
    s32 c8;
    void (*funcC)(MpvMcArgs *mc);
    void (*funcY)(MpvMcArgs *mc);
    s32 hy;
    s32 hc;

    sC = ref->strideC;
    set = h->params[3];
    col = h->mbCol;
    row = h->mbRow;
    sY = ref->strideY;
    c8 = col << 3;
    pos->offC = c8 + (row << 3) * sC;
    pos->offY = (col << 4) + (row << 4) * ref->strideY;
    y = mv->y;
    x = mv->x;
    hy = x & 1;
    offY = (x >> 1) + (y >> 1) * sY;
    pY = pos->offY;
    funcY = (void (*)(MpvMcArgs *))lbl_805CA920[set][y & 1][hy];
    cx = x / 2;
    offC = (cx >> 1) + ((y / 2) >> 1) * sC;
    offC = pos->offC + offC;
    offY = pY + offY;
    funcC = (void (*)(MpvMcArgs *))lbl_805CA940[set][(y / 2) & 1][cx & 1];
    hc = cx & 1;
    hc &= set;
    hy &= set;
    mc = &h->sub078.mc;
    mc->stride = sC;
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
}
#pragma opt_propagation reset
#pragma opt_lifetimes reset
"""
_F["A2"] = """#pragma opt_propagation off
#pragma opt_lifetimes off
void fn_803DF3A0(MpvHandle *h, s16 *coef, MpvMbPos *pos, MpvPlanes *ref, MpvMotion *mv) {
    s32 sC;
    s32 row;
    s32 cx;
    u8 *src2;
    s32 sY;
    s32 pY;
    s32 offC;
    s32 offY;
    MpvMcArgs *mc;
    s32 col;
    s32 x;
    u8 *src1;
    s32 y;
    u8 *src0;
    s32 set;
    s32 c8;
    void (*funcC)(MpvMcArgs *mc);
    void (*funcY)(MpvMcArgs *mc);
    s32 hy;
    s32 hc;

    sC = ref->strideC;
    set = h->params[3];
    col = h->mbCol;
    row = h->mbRow;
    sY = ref->strideY;
    c8 = col << 3;
    pos->offC = c8 + (row << 3) * sC;
    pos->offY = (col << 4) + (row << 4) * ref->strideY;
    y = mv->y;
    x = mv->x;
    hy = x & 1;
    offY = (x >> 1) + (y >> 1) * sY;
    pY = pos->offY;
    funcY = (void (*)(MpvMcArgs *))lbl_805CA920[set][y & 1][hy];
    cx = x / 2;
    offC = (cx >> 1) + ((y / 2) >> 1) * sC;
    offC = pos->offC + offC;
    offY = pY + offY;
    hc = cx & 1;
    funcC = (void (*)(MpvMcArgs *))lbl_805CA940[set][(y / 2) & 1][hc];
    hc &= set;
    hy &= set;
    mc = &h->sub078.mc;
    mc->stride = sC;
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
}
#pragma opt_propagation reset
#pragma opt_lifetimes reset
"""
REPL = {"cur": []}
for _n, _f in _F.items():
    REPL[_n] = [(CUR, _f)]
# Notes (wave 60 C1, measured with pprobe rows and the dataflow colour match, values off retail):
#   w59               39 rows, 21 of 68   (the wave 59 source)
#   blk_t             48 rows, 23 of 66   n1 with t declared in an inner block: an inner-block local
#                                         is numbered as the last declared local (lowest), not as a temp
#   c8                45 rows, 19 of 66   n1 with c8 = col << 3 declared last
#   pY                41 rows, 20 of 66   n1 with pY = pos->offY declared before set
#   c8_pY_blk_t       48 rows, 19 of 66
#   lton              52 rows, 26 of 68   n1 under opt_lifetimes on: offC's and offY's second webs
#                                         are numbered right after the declared locals (v57, v58),
#                                         below set << 4; hy &= set, hc &= set and x = x / 2 keep
#                                         one web
#   lton_reuse        81 rows, 35 of 66   opt_lifetimes on, x and y reused for the chroma vector
#   ltoff_funcYfirst  41 rows, 20 of 66   n1 with the luma table read before x / 2
#   A1                 2 rows,  1 of 67   the model's first 0-off configuration; hc = cx & 1 after
#                                         funcC's [cx & 1] made cx & 1 a common subexpression
#   A2                 0 rows,  0 of 66   A1 indexing funcC by hc (hc = cx & 1 first): the source now
# tools/lifenum.py (X2) on the wave 59 source: declaration orders and dead initialisers alone, best
# 18 values off (opt_lifetimes off, the 15 locals before the function-pointer declarations); on lton
# 23.  The values left were back-end temporaries, which only the source forms above renumber.
