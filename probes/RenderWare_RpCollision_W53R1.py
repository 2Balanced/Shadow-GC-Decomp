"""Wave 53 (R1): fn_80441188: colsim wants the tree descent's axis (v42) numbered after v57
(declared earlier / in an outer scope)."""
SCORE = ["fn_80441188"]
AX = "                    u32 axis = split->left.type & 0xC;\n                    float start = *(float *)((u8 *)&leaves.line.start + axis);\n"
AXA = "                    float start = *(float *)((u8 *)&leaves.line.start + (axis = split->left.type & 0xC));\n"
AXB = "                    float start;\n"
AXB2 = "                    float delta = *(float *)((u8 *)&leaves.line.delta + axis);\n"
SPOTS = {
 "top": "    R1SectorLineIter sectors;\n",
 "top2": "    R1CollTriangle triangle;\n",
 "sect": "        R1WorldSector *sector;\n",
 "sect2": "        R1CollTree *tree;\n",
 "tri": "            R1V3d *vertices = sector->m_vertices;\n",
 "lv0": "                u16 i;\n",
 "lv2": "                u16 count;\n",
}
REPL = {}
for k, spot in SPOTS.items():
    ind = spot[:len(spot) - len(spot.lstrip())]
    if k == "tri":
        before = None
    else:
        REPL["b_" + k] = [(spot, ind + "u32 axis;\n" + spot), (AX, AXA)]
    REPL["a_" + k] = [(spot, spot + ind + "u32 axis;\n"), (AX, AXA)]
