MAC = r"""#define MPV_SET_BLOCKS(h, pos) \
    do { \
        (h)->blocks[0].dst = (h)->bufU + (pos).offC; \
        (h)->blocks[1].dst = (h)->bufV + (pos).offC; \
        (h)->blocks[2].dst = (h)->bufY + (pos).offY; \
        (h)->blocks[3].dst = (h)->blocks[2].dst + 8; \
        (h)->blocks[4].dst = (h)->blocks[2].dst + (h)->strideY * 8; \
        (h)->blocks[5].dst = (h)->blocks[4].dst + 8; \
    } while (0)
"""
INL = """static void MpvSetBlocks(MpvHandle *h, MpvMbPos *pos) {
    h->blocks[0].dst = h->bufU + pos->offC;
    h->blocks[1].dst = h->bufV + pos->offC;
    h->blocks[2].dst = h->bufY + pos->offY;
    h->blocks[3].dst = h->blocks[2].dst + 8;
    h->blocks[4].dst = h->blocks[2].dst + h->strideY * 8;
    h->blocks[5].dst = h->blocks[4].dst + 8;
}
#define MPV_SET_BLOCKS(h, pos) MpvSetBlocks(h, &(pos))
"""
INL2 = """static void MpvSetBlocks(MpvBlockDst *b, MpvHandle *h, MpvMbPos *pos) {
    b[0].dst = h->bufU + pos->offC;
    b[1].dst = h->bufV + pos->offC;
    b[2].dst = h->bufY + pos->offY;
    b[3].dst = b[2].dst + 8;
    b[4].dst = b[2].dst + h->strideY * 8;
    b[5].dst = b[4].dst + 8;
}
#define MPV_SET_BLOCKS(h, pos) MpvSetBlocks((h)->blocks, h, &(pos))
"""
MAC3 = MAC.replace("    do { " + chr(92) + chr(10), "    do { " + chr(92) + chr(10) + "        MpvBlockDst *b_ = (h)->blocks; " + chr(92) + chr(10)).replace("(h)->blocks[", "b_[")
REPL = {"m1": [(MAC, INL)], "m2": [(MAC, INL2)], "m3": [(MAC, MAC3)],
        "m4": [("    fn_803DF124(blk, h->blocks, h->unk34C);\n}\n\n/* A macroblock predicted from the forward", "    fn_803DF124(blk, &h->blocks[0], h->unk34C);\n}\n\n/* A macroblock predicted from the forward")]}
SCORE = ["fn_803DF618", "fn_803DF540", "fn_803DF6CC"]
