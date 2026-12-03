OLD = """    PIC_AT(blk, u8 *, 0x28) = (u8 *)h + 0x358;
    PIC_AT(blk, u8 *, 0x1C) = (u8 *)h + 0xBA0;
    flag[5] = ((MpvBlockFunc)h->idctFunc)(h, blk);
"""
FN = "s32 fn_803D548C(MpvHandle *h) {"
H = """static inline u8 *MpvBlkOf(u8 *b) { return b; }
static inline MpvHandle *MpvHOf(MpvHandle *h) { return h; }
static inline u8 *MpvBlkH(MpvHandle *h) { return (u8 *)h + 0x44; }
"""
def R(s): return [(OLD, s), (FN, H + FN)]
P = """    PIC_AT(blk, u8 *, 0x28) = (u8 *)h + 0x358;
    PIC_AT(blk, u8 *, 0x1C) = (u8 *)h + 0xBA0;
"""
REPL = {
    "b1": R(P + "    flag[5] = ((MpvBlockFunc)h->idctFunc)(h, MpvBlkOf(blk));\n"),
    "b2": R(P + "    flag[5] = ((MpvBlockFunc)h->idctFunc)(MpvHOf(h), MpvBlkOf(blk));\n"),
    "b3": R(P + "    flag[5] = ((MpvBlockFunc)h->idctFunc)(MpvHOf(h), blk);\n"),
    "b4": R(P + "    flag[5] = ((MpvBlockFunc)h->idctFunc)(h, MpvBlkH(h));\n"),
    "b5": R(P + "    flag[5] = ((MpvBlockFunc)h->idctFunc)(h, (u8 *)(u32)blk);\n"),
    "b6": R(P + "    flag[5] = ((MpvBlockFunc)h->idctFunc)(h, &*blk);\n"),
    "b7": R(P + "    flag[5] = ((MpvBlockFunc)MpvHOf(h)->idctFunc)(h, MpvBlkOf(blk));\n"),
}
SCORE = ["fn_803D548C"]
