"""Wave 42, RenderWare/RpCollision.c: fn_80440670 (the create helper's parameter order and its
error path)."""
SCORE = ["fn_80440670"]
NL = chr(10)
SIG = "static inline R1CollTree *R1CollTreeCreate(u16 numSplits, u16 numTriangles, u32 flags,"
CALL = "tree = R1CollTreeCreate(header.numSplits, header.numTriangles, header.flags, &bbox);"
ERR = ("    if (tree == NULL) {" + NL +
       "        R1Error error;" + NL +
       "        error.pluginID = 0x11D;" + NL +
       "        error.errorCode = fn_8047DC28(0x80000013, size);" + NL +
       "        fn_8047DB84(&error);" + NL +
       "        return NULL;" + NL +
       "    }" + NL)
TAIL = ("    if ((flags & 1) != 0) {" + NL +
        "        tree->map = (u16 *)(((u32)next + 1) & ~1);" + NL +
        "    } else {" + NL +
        "        tree->map = NULL;" + NL +
        "    }" + NL +
        "    return tree;" + NL)
ERR2 = ("    if (tree == NULL) {" + NL +
        "        R1Error error;" + NL +
        "        error.pluginID = 0x11D;" + NL +
        "        error.errorCode = fn_8047DC28(0x80000013, size);" + NL +
        "        fn_8047DB84(&error);" + NL +
        "    } else {" + NL)
TAIL2 = ("    if ((flags & 1) != 0) {" + NL +
         "        tree->map = (u16 *)(((u32)next + 1) & ~1);" + NL +
         "    } else {" + NL +
         "        tree->map = NULL;" + NL +
         "    }" + NL +
         "    }" + NL +
         "    return tree;" + NL)
SWAP = [(SIG, "static inline R1CollTree *R1CollTreeCreate(u16 numTriangles, u16 numSplits, u32 flags,"),
        (CALL, "tree = R1CollTreeCreate(header.numTriangles, header.numSplits, header.flags, &bbox);")]
REPL = {
    "base": [],
    "swap": SWAP,
    "else": [(ERR, ERR2), (TAIL, TAIL2)],
    "swap_else": SWAP + [(ERR, ERR2), (TAIL, TAIL2)],
    "u32p": [(SIG, "static inline R1CollTree *R1CollTreeCreate(u32 numSplits, u32 numTriangles, u32 flags,")],
    "u32p_else": [(SIG, "static inline R1CollTree *R1CollTreeCreate(u32 numSplits, u32 numTriangles, u32 flags,"), (ERR, ERR2), (TAIL, TAIL2)],
    "u32p_swap_else": [(SIG, "static inline R1CollTree *R1CollTreeCreate(u32 numTriangles, u32 numSplits, u32 flags,"), (CALL, "tree = R1CollTreeCreate(header.numTriangles, header.numSplits, header.flags, &bbox);"), (ERR, ERR2), (TAIL, TAIL2)],
    "flagsfirst_else": [(SIG, "static inline R1CollTree *R1CollTreeCreate(u32 flags, u16 numSplits, u16 numTriangles,"), (" u32 flags," + NL + "                                           const R1BBox *bbox) {", NL + "                                           const R1BBox *bbox) {"), (CALL, "tree = R1CollTreeCreate(header.flags, header.numSplits, header.numTriangles, &bbox);"), (ERR, ERR2), (TAIL, TAIL2)],
}
