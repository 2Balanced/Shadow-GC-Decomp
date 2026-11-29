"""Wave 42, RenderWare/RpCollision.c: fn_80440670, the split loop's locals at the top (C89)."""
SCORE = ["fn_80440670"]
NL = chr(10)
D = "    R1CollTree *tree;" + NL + "    u8 *next;" + NL + "    s32 size = sizeof(R1CollTree);" + NL
M = "    tree = (R1CollTree *)R1Malloc(size, 0x3002C);" + NL + "    if (tree == NULL) {" + NL
R = "        return NULL;" + NL + "    }" + NL + "    tree->flags = flags;" + NL
MEM = [(D, "    void *memory;" + NL + D), (M, "    memory = R1Malloc(size, 0x3002C);" + NL + "    if (memory == NULL) {" + NL),
       (R, "        return NULL;" + NL + "    }" + NL + "    tree = (R1CollTree *)memory;" + NL + "    tree->flags = flags;" + NL)]
CD = "    R1CollStreamHeader header;" + NL + "    R1BBox bbox;" + NL + "    R1CollTree *tree;" + NL + "    u32 version;" + NL
BD = ("        u32 size = tree->numSplits * sizeof(R1CollSplit);" + NL + "        R1CollSplit *split;" + NL + "        u32 i;" + NL)
BD2 = "        size = tree->numSplits * sizeof(R1CollSplit);" + NL
def top(order):
    names = {"t": "    R1CollTree *tree;", "s": "    R1CollSplit *split;", "i": "    u32 i;", "z": "    u32 size;", "h": "    R1CollStreamHeader header;", "b": "    R1BBox bbox;", "v": "    u32 version;"}
    return [(CD, "".join(names[c] + NL for c in order)), (BD, BD2)]
REPL = {"base": []}
for o in ["hbtvszi", "hbtvisz", "hbtvzsi", "tszihbv", "tiszhbv", "hbvtisz", "hbvizst", "hbvsizt"]:
    REPL[o] = top(o)
    REPL["m" + o] = MEM + top(o)
