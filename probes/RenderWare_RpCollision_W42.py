"""Wave 42, RenderWare/RpCollision.c: fn_80440468 (retail keeps the size in the register the split
count takes later, r28)."""
SCORE = ["fn_80440468"]
NL = chr(10)
A = ("    s32 size;" + NL + "    R1CollStreamHeader header;" + NL +
     "    size = tree->numSplits * sizeof(R1CollSplit) + 0x30;" + NL +
     "    if ((tree->flags & 1) != 0) size += tree->numTriangles * sizeof(u16);" + NL)
REPL = {
    "base": [],
    "u32": [(A, A.replace("s32 size", "u32 size"))],
    "after": [(A, "    R1CollStreamHeader header;" + NL + "    s32 size;" + NL +
               "    size = tree->numSplits * sizeof(R1CollSplit) + 0x30;" + NL +
               "    if ((tree->flags & 1) != 0) size += tree->numTriangles * sizeof(u16);" + NL)],
    "tern": [(A, "    s32 size;" + NL + "    R1CollStreamHeader header;" + NL +
              "    size = tree->numSplits * sizeof(R1CollSplit) + 0x30 + ((tree->flags & 1) ? tree->numTriangles * sizeof(u16) : 0);" + NL)],
    "inl": [(A, "    s32 size;" + NL + "    R1CollStreamHeader header;" + NL +
             "    size = R1CollTreeSize(tree);" + NL)],
    "inl2": [(A, "    R1CollStreamHeader header;" + NL +
              "    s32 size = R1CollTreeSize(tree);" + NL)],
    "int": [(A, A.replace("s32 size", "int size"))],
}
XTRA_INL = ("static inline s32 R1CollTreeSize(const R1CollTree *tree) {" + NL +
            "    s32 size = tree->numSplits * sizeof(R1CollSplit) + 0x30;" + NL +
            "    if ((tree->flags & 1) != 0) size += tree->numTriangles * sizeof(u16);" + NL +
            "    return size;" + NL + "}" + NL)
ANCHOR = "const R1CollTree *fn_80440468("
for k in ("inl", "inl2"):
    REPL[k] = [(ANCHOR, XTRA_INL + ANCHOR)] + REPL[k]
