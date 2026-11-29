"""Wave 42, RenderWare/RpCollision.c: fn_80440670 written without the create helper, the
allocation in a local of its own."""
SCORE = ["fn_80440670"]
NL = chr(10)
CALL = "    tree = R1CollTreeCreate(header.numTriangles, header.numSplits, header.flags, &bbox);" + NL
def body(memdecl_first=False, nextmem=True, initelse=True):
    b = "    {" + NL
    b += "        void *memory;" + NL + "        u8 *next;" + NL + "        s32 size = sizeof(R1CollTree);" + NL
    b += "        if (numSplits != 0) size = numSplits * sizeof(R1CollSplit) + sizeof(R1CollTree) + 0xF;" + NL
    b += "        if ((flags & 1) != 0) size += numTriangles * sizeof(u16) + 1;" + NL
    b += "        memory = R1Malloc(size, 0x3002C);" + NL
    b += "        if (memory == NULL) {" + NL
    b += "            R1Error error;" + NL + "            error.pluginID = 0x11D;" + NL
    b += "            error.errorCode = fn_8047DC28(0x80000013, size);" + NL + "            fn_8047DB84(&error);" + NL
    b += "            tree = NULL;" + NL + "        } else {" + NL
    b += "            tree = (R1CollTree *)memory;" + NL
    b += "            tree->flags = flags;" + NL + "            tree->numTriangles = numTriangles;" + NL + "            tree->numSplits = numSplits;" + NL
    b += "            tree->bbox = bbox;" + NL
    b += ("            next = (u8 *)memory + sizeof(R1CollTree);" if nextmem else "            next = (u8 *)(tree + 1);") + NL
    b += "            if (numSplits != 0) {" + NL + "                next = (u8 *)(((u32)next + 0xF) & ~0xF);" + NL
    b += "                tree->splits = (R1CollSplit *)next;" + NL + "                next += numSplits * sizeof(R1CollSplit);" + NL
    b += "            } else {" + NL + "                tree->splits = NULL;" + NL + "            }" + NL
    b += "            if ((flags & 1) != 0) {" + NL + "                tree->map = (u16 *)(((u32)next + 1) & ~1);" + NL
    b += "            } else {" + NL + "                tree->map = NULL;" + NL + "            }" + NL
    b += "        }" + NL + "    }" + NL
    return b
PRE = "    bbox.inf = header.inf;" + NL + "    bbox.sup = header.sup;" + NL
DECL = "    R1CollTree *tree;" + NL + "    u32 version;" + NL
NS = "    numSplits = header.numSplits;" + NL
NT = "    numTriangles = header.numTriangles;" + NL
FL = "    flags = header.flags;" + NL
DA = "    u16 numTriangles;" + NL + "    u16 numSplits;" + NL + "    u32 flags;" + NL
DB = "    u16 numSplits;" + NL + "    u16 numTriangles;" + NL + "    u32 flags;" + NL
REPL = {
    "base": [],
    "a": [(DECL, DECL + DA), (PRE, NS + PRE + NT + FL), (CALL, body())],
    "b": [(DECL, DECL + DB), (PRE, NS + PRE + NT + FL), (CALL, body())],
    "c": [(DECL, DECL + DA), (PRE, NS + PRE + NT + FL), (CALL, body(nextmem=False))],
    "d": [(DECL, DA + DECL), (PRE, NS + PRE + NT + FL), (CALL, body())],
    "e": [(DECL, DECL + DA), (PRE, PRE + NS + NT + FL), (CALL, body())],
}
