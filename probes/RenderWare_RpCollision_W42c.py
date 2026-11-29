"""Wave 42, RenderWare/RpCollision.c: fn_80440670 written without the create helper."""
SCORE = ["fn_80440670"]
NL = chr(10)
CALL = "    tree = R1CollTreeCreate(header.numTriangles, header.numSplits, header.flags, &bbox);" + NL
BODY = """    {
        u8 *next;
        s32 size = sizeof(R1CollTree);
        if (numSplits != 0) size = numSplits * sizeof(R1CollSplit) + sizeof(R1CollTree) + 0xF;
        if ((flags & 1) != 0) size += numTriangles * sizeof(u16) + 1;
        tree = (R1CollTree *)R1Malloc(size, 0x3002C);
        if (tree == NULL) {
            R1Error error;
            error.pluginID = 0x11D;
            error.errorCode = fn_8047DC28(0x80000013, size);
            fn_8047DB84(&error);
            tree = NULL;
        } else {
            tree->flags = flags;
            tree->numTriangles = numTriangles;
            tree->numSplits = numSplits;
            tree->bbox = bbox;
            next = (u8 *)(tree + 1);
            if (numSplits != 0) {
                next = (u8 *)(((u32)next + 0xF) & ~0xF);
                tree->splits = (R1CollSplit *)next;
                next += numSplits * sizeof(R1CollSplit);
            } else {
                tree->splits = NULL;
            }
            if ((flags & 1) != 0) {
                tree->map = (u16 *)(((u32)next + 1) & ~1);
            } else {
                tree->map = NULL;
            }
        }
    }
"""
PRE = "    bbox.inf = header.inf;" + NL + "    bbox.sup = header.sup;" + NL
DECL = "    R1CollTree *tree;" + NL + "    u32 version;" + NL
def v(decls, pre):
    return [(DECL, DECL + decls), (PRE, pre), (CALL, BODY)]
NS = "    numSplits = header.numSplits;" + NL
NT = "    numTriangles = header.numTriangles;" + NL
FL = "    flags = header.flags;" + NL
REPL = {
    "base": [],
    "a": v("    u16 numTriangles;" + NL + "    u16 numSplits;" + NL + "    u32 flags;" + NL, NS + PRE + NT + FL),
    "b": v("    u16 numSplits;" + NL + "    u16 numTriangles;" + NL + "    u32 flags;" + NL, NS + PRE + NT + FL),
    "c": v("    u32 flags;" + NL + "    u16 numTriangles;" + NL + "    u16 numSplits;" + NL, NS + PRE + NT + FL),
    "d": v("    u16 numTriangles;" + NL + "    u16 numSplits;" + NL + "    u32 flags;" + NL, PRE + NS + NT + FL),
    "e": v("    u16 numTriangles;" + NL + "    u16 numSplits;" + NL + "    u32 flags;" + NL, FL + NS + NT + PRE),
}
