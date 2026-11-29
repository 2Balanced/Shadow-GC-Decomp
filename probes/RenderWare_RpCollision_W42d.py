"""Wave 42, RenderWare/RpCollision.c: fn_80440670, the create helper's tree variable (retail
copies the allocation into the caller's saved register right away)."""
SCORE = ["fn_80440670"]
NL = chr(10)
D = "    R1CollTree *tree;" + NL + "    u8 *next;" + NL + "    s32 size = sizeof(R1CollTree);" + NL
M = "    tree = (R1CollTree *)R1Malloc(size, 0x3002C);" + NL + "    if (tree == NULL) {" + NL
R = "        return NULL;" + NL + "    }" + NL + "    tree->flags = flags;" + NL
N = "    next = (u8 *)(tree + 1);" + NL
C = "    tree = R1CollTreeCreate(header.numTriangles, header.numSplits, header.flags, &bbox);" + NL + "    if (tree == NULL) return NULL;" + NL
REPL = {
    "base": [],
    "mem": [(D, "    void *memory;" + NL + D), (M, "    memory = R1Malloc(size, 0x3002C);" + NL + "    if (memory == NULL) {" + NL),
            (R, "        return NULL;" + NL + "    }" + NL + "    tree = (R1CollTree *)memory;" + NL + "    tree->flags = flags;" + NL)],
    "mem2": [(D, "    void *memory;" + NL + D), (M, "    memory = R1Malloc(size, 0x3002C);" + NL + "    if (memory == NULL) {" + NL),
             (R, "        return NULL;" + NL + "    }" + NL + "    tree = (R1CollTree *)memory;" + NL + "    tree->flags = flags;" + NL),
             (N, "    next = (u8 *)memory + sizeof(R1CollTree);" + NL)],
    "nextb": [(N, "    next = (u8 *)tree + sizeof(R1CollTree);" + NL)],
    "declnext": [(D, "    u8 *next;" + NL + "    R1CollTree *tree;" + NL + "    s32 size = sizeof(R1CollTree);" + NL)],
    "declsize": [(D, "    s32 size = sizeof(R1CollTree);" + NL + "    R1CollTree *tree;" + NL + "    u8 *next;" + NL)],
    "callif": [(C, "    if ((tree = R1CollTreeCreate(header.numTriangles, header.numSplits, header.flags, &bbox)) == NULL) return NULL;" + NL)],
    "callnot": [(C, "    tree = R1CollTreeCreate(header.numTriangles, header.numSplits, header.flags, &bbox);" + NL + "    if (!tree) return NULL;" + NL)],
}
