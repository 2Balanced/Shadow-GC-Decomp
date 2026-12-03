NL = chr(10)
OLD594 = """void fn_803D594C(MpvHandle *h) {
    s32 n;

    fn_803DB4D8((u8 *)h + 0xCC);
    fn_803E0CB4((u8 *)h + 0xCC);
    n = 4;
    if (h->params[5] == 0) {
        n = -1;
    }
    PIC_AT(h, s32, 0x154) = n;
    MpvSetBlocks((MpvBlkOut *)((u8 *)h + 0x158), (u8 *)h + 0xD20);
}"""
OLD590 = """void fn_803D590C(MpvHandle *h) {
    s32 n = 4;

    if (h->params[5] == 0) {
        n = -1;
    }
    h->blocks[0].unk00 = n;
    MpvSetStrides((MpvBlkOut *)((u8 *)h + 0x124), h->frame.bwd.strideC, h->frame.bwd.strideY);
}"""
ACC = """/* The IDCT's two output descriptions (0x120, 0x154): the block count and the six blocks. */
typedef struct MpvIdctOut {
    s32 n;                      /* 0x00 */
    MpvBlkOut blk[6];           /* 0x04 */
} MpvIdctOut;

static MpvIdctOut *MpvGetIdctOut(MpvHandle *h, s32 i) {
    return (MpvIdctOut *)((u8 *)h + 0x120) + i;
}

"""
N594 = """#pragma opt_common_subs off
void fn_803D594C(MpvHandle *h) {
    MpvIdctOut *o;
    MpvBlkOut *out;
    u8 *buf;
    s32 n;

    fn_803DB4D8((u8 *)h + 0xCC);
    fn_803E0CB4((u8 *)h + 0xCC);
    o = MpvGetIdctOut(h, 1);
    out = o->blk;
    buf = (u8 *)h + 0xD20;
    n = 4;
    if (h->params[5] == 0) {
        n = -1;
    }
    o->n = n;
    MpvSetBlocks(out, buf);
}
#pragma opt_common_subs reset"""
N590 = """void fn_803D590C(MpvHandle *h) {
    MpvIdctOut *o;
    MpvBlkOut *out;
    s32 n;

    o = MpvGetIdctOut(h, 0);
    out = o->blk;
    n = 4;
    if (h->params[5] == 0) {
        n = -1;
    }
    o->n = n;
    MpvSetStrides(out, h->frame.bwd.strideC, h->frame.bwd.strideY);
}"""
STR = "/* The strides the IDCT writes the six blocks with"
REPL = {
    "a": [(OLD594, N594), (OLD590, N590), (STR, ACC + STR)],
    "b": [(OLD594, N594.replace("    MpvSetBlocks(out, buf);", "    MpvSetBlocks(o->blk, buf);").replace("    out = o->blk;\n", "")),
          (OLD590, N590.replace("    MpvSetStrides(out,", "    MpvSetStrides(o->blk,").replace("    out = o->blk;\n", "")), (STR, ACC + STR)],
}
SCORE = ["fn_803D590C", "fn_803D594C"]
SB = ("    out[0].dst = buf;\n    out[1].dst = buf;\n    out[2].dst = buf;\n    out[3].dst = buf;\n    out[4].dst = buf;\n    out[5].dst = buf;\n"
      "    out[0].stride = 8;\n    out[1].stride = 8;\n    out[2].stride = 8;\n    out[3].stride = 8;\n    out[4].stride = 8;\n    out[5].stride = 8;\n")
SS = ("    out[0].stride = h->frame.bwd.strideC;\n    out[1].stride = h->frame.bwd.strideC;\n    out[2].stride = h->frame.bwd.strideY;\n"
      "    out[3].stride = h->frame.bwd.strideY;\n    out[4].stride = h->frame.bwd.strideY;\n    out[5].stride = h->frame.bwd.strideY;\n")
REPL["c"] = [(OLD594, N594.replace("    MpvSetBlocks(out, buf);\n", SB)), (OLD590, N590.replace("    MpvSetStrides(out, h->frame.bwd.strideC, h->frame.bwd.strideY);\n", SS)), (STR, ACC + STR)]
import itertools
C594 = N594.replace("    MpvSetBlocks(out, buf);\n", SB)
C590 = N590.replace("    MpvSetStrides(out, h->frame.bwd.strideC, h->frame.bwd.strideY);\n", SS)
SS2 = ("    s = h->frame.bwd.strideC;\n    out[0].stride = s;\n    out[1].stride = s;\n    s = h->frame.bwd.strideY;\n"
       "    out[2].stride = s;\n    out[3].stride = s;\n    out[4].stride = s;\n    out[5].stride = s;\n")
C590b = N590.replace("    MpvSetStrides(out, h->frame.bwd.strideC, h->frame.bwd.strideY);\n", SS2).replace("    s32 n;\n", "    s32 n;\n    s32 s;\n")
DECLS = ["    MpvIdctOut *o;\n", "    MpvBlkOut *out;\n", "    u8 *buf;\n", "    s32 n;\n"]
STMS = ["    o = MpvGetIdctOut(h, 1);\n    out = o->blk;\n", "    buf = (u8 *)h + 0xD20;\n", "    n = 4;\n"]
REPL = {}
for dp in itertools.permutations(range(4)):
    for sp in itertools.permutations(range(3)):
        if sp[2] != 2 and sp != (2, 0, 1) and sp != (2, 1, 0):
            pass
        c = C594.replace("".join(DECLS), "".join(DECLS[i] for i in dp)).replace("".join(STMS), "".join(STMS[i] for i in sp))
        REPL["d%s_s%s" % ("".join(map(str, dp)), "".join(map(str, sp)))] = [(OLD594, c), (OLD590, C590b), (STR, ACC + STR)]
