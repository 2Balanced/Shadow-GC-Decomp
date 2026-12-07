"""Wave 53 (R1): fn_80441188: the tree descent's axis (v42) as a later web (the sector descent's
plane type in the same variable first) or an inline's local, so that it is numbered after v57."""
SCORE = ["fn_80441188"]
AX = "                    u32 axis = split->left.type & 0xC;\n                    float start = *(float *)((u8 *)&leaves.line.start + axis);\n"
AXA = "                    float start = *(float *)((u8 *)&leaves.line.start + (axis = split->left.type & 0xC));\n"
TOP = "    R1CollTriangle triangle;\n"
ANCH = "/* Line query: calls back"
PT = "            float start = *(float *)((u8 *)&sectors.line.start + plane->type);\n"
INL = """static inline u32 R1SplitAxis(const R1CollSplit *split) {
    u32 axis = split->left.type & 0xC;
    return axis;
}

"""
INL2 = """static inline u32 R1SplitAxis(const R1CollSplit *split) {
    return split->left.type & 0xC;
}

"""
REPL = {
 "web": [(TOP, TOP + "    u32 axis;\n"), (AX, AXA), (PT, "            float start = *(float *)((u8 *)&sectors.line.start + (axis = plane->type));\n")],
 "inl": [(ANCH, INL + ANCH), (AX, AX.replace("split->left.type & 0xC", "R1SplitAxis(split)"))],
 "inl2": [(ANCH, INL2 + ANCH), (AX, AX.replace("split->left.type & 0xC", "R1SplitAxis(split)"))],
 "inl_nc": [(ANCH, INL.replace("const ", "") + ANCH), (AX, AX.replace("split->left.type & 0xC", "R1SplitAxis(split)"))],
}
