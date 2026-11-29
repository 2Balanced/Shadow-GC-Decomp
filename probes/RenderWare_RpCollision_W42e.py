"""Wave 42, RenderWare/RpCollision.c: fn_80440670, caller declarations (with the memory local)."""
SCORE = ["fn_80440670"]
NL = chr(10)
D = "    R1CollTree *tree;" + NL + "    u8 *next;" + NL + "    s32 size = sizeof(R1CollTree);" + NL
M = "    tree = (R1CollTree *)R1Malloc(size, 0x3002C);" + NL + "    if (tree == NULL) {" + NL
R = "        return NULL;" + NL + "    }" + NL + "    tree->flags = flags;" + NL
MEM = [(D, "    void *memory;" + NL + D), (M, "    memory = R1Malloc(size, 0x3002C);" + NL + "    if (memory == NULL) {" + NL),
       (R, "        return NULL;" + NL + "    }" + NL + "    tree = (R1CollTree *)memory;" + NL + "    tree->flags = flags;" + NL)]
CD = "    R1CollStreamHeader header;" + NL + "    R1BBox bbox;" + NL + "    R1CollTree *tree;" + NL + "    u32 version;" + NL
REPL = {
    "base": [],
    "mem": MEM,
    "t1": MEM + [(CD, "    R1CollTree *tree;" + NL + "    R1CollStreamHeader header;" + NL + "    R1BBox bbox;" + NL + "    u32 version;" + NL)],
    "t2": MEM + [(CD, "    u32 version;" + NL + "    R1CollStreamHeader header;" + NL + "    R1BBox bbox;" + NL + "    R1CollTree *tree;" + NL)],
    "t3": [(CD, "    R1CollTree *tree;" + NL + "    R1CollStreamHeader header;" + NL + "    R1BBox bbox;" + NL + "    u32 version;" + NL)],
    "t4": MEM + [(CD, "    R1CollStreamHeader header;" + NL + "    R1CollTree *tree;" + NL + "    R1BBox bbox;" + NL + "    u32 version;" + NL)],
    "t5": MEM + [(CD, "    u32 version;" + NL + "    R1CollTree *tree;" + NL + "    R1CollStreamHeader header;" + NL + "    R1BBox bbox;" + NL)],
}
