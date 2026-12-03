import itertools
NL = chr(10)
OLD = """    PIC_AT(h, s32, 0x68) = h->quantScale;
    PIC_AT(h, u8 *, 0x64) = h->qNonIntra;
    PIC_AT(h, s32, 0x74) = 1;
"""
L = ["    PIC_AT(%s, s32, 0x%X) = h->quantScale;\n", "    PIC_AT(%s, u8 *, 0x%X) = h->qNonIntra;\n", "    PIC_AT(%s, s32, 0x%X) = 1;\n"]
OFF = [0x68, 0x64, 0x74]
REPL = {}
for mask in range(1, 8):
    s = ""
    for i in range(3):
        if mask & (1 << i):
            s += L[i] % ("blk", OFF[i] - 0x44)
        else:
            s += L[i] % ("h", OFF[i])
    REPL["m%d" % mask] = [(OLD, s)]
    REPL["m%dc" % mask] = [(OLD, s), ("    PIC_AT(h, s32, 0xA0) = cbp;", "    PIC_AT(blk, s32, 0x5C) = cbp;")]
SCORE = ["fn_803D53D8"]
