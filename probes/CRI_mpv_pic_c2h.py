NL = chr(10)
OLD = """    PIC_AT(blk, u8 *, 0x28) = (u8 *)h + 0x358;
    PIC_AT(blk, u8 *, 0x1C) = (u8 *)h + 0xBA0;
    flag[5] = ((MpvBlockFunc)h->idctFunc)(h, blk);
"""
FN = "s32 fn_803D548C(MpvHandle *h) {"
H1 = """static inline u8 MpvIntraBlk(MpvHandle *h, u8 *blk, u8 *coef, u8 *dc) {
    PIC_AT(blk, u8 *, 0x28) = dc;
    PIC_AT(blk, u8 *, 0x1C) = coef;
    return ((MpvBlockFunc)h->idctFunc)(h, blk);
}

"""
H2 = """static inline u8 MpvIntraBlk(u8 *dc, u8 *coef, u8 *blk, MpvHandle *h) {
    PIC_AT(blk, u8 *, 0x28) = dc;
    PIC_AT(blk, u8 *, 0x1C) = coef;
    return ((MpvBlockFunc)h->idctFunc)(h, blk);
}

"""
H3 = """static inline void MpvSetDc(u8 *blk, u8 *dc, u8 *coef) {
    PIC_AT(blk, u8 *, 0x28) = dc;
    PIC_AT(blk, u8 *, 0x1C) = coef;
}

"""
REPL = {
    "h1": [(OLD, "    flag[5] = MpvIntraBlk(h, blk, (u8 *)h + 0xBA0, (u8 *)h + 0x358);\n"), (FN, H1 + FN)],
    "h2": [(OLD, "    flag[5] = MpvIntraBlk((u8 *)h + 0x358, (u8 *)h + 0xBA0, blk, h);\n"), (FN, H2 + FN)],
    "h3": [(OLD, "    MpvSetDc(blk, (u8 *)h + 0x358, (u8 *)h + 0xBA0);\n    flag[5] = ((MpvBlockFunc)h->idctFunc)(h, blk);\n"), (FN, H3 + FN)],
    "h4": [(OLD, "    flag[5] = (MpvSetDc(blk, (u8 *)h + 0x358, (u8 *)h + 0xBA0), ((MpvBlockFunc)h->idctFunc)(h, blk));\n"), (FN, H3 + FN)],
}
SCORE = ["fn_803D548C"]
