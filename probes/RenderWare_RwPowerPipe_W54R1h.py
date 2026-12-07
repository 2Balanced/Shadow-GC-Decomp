"""Wave 54 (R1): fn_8049C1E0: one function-scope `def` for the block-size loop and the
initialisation loops (which web keeps the declared number)."""
SCORE = ["fn_8049C1E0"]
D = "                RwDlNodeDefinition *def = pipeline->nodes[i].nodeDef;\n"
ND = "                RwDlNodeDefinition *def = n->nodeDef;\n"
SS = "            RwUInt32 sortSize;\n"
TOP = "            RwDlTopSortData *sortDst;\n"
TS = "            RwUInt32 tempSize;\n"
DD = "            RwDlNodeDefinition *def;\n"
def mk(where, nd_count):
    r = [where, (D, "                def = pipeline->nodes[i].nodeDef;\n")]
    return r
REPL = {}
for nm, w in (("last", (SS, SS + DD)), ("first", (TOP, DD + TOP)), ("mid", (TS, TS + DD))):
    REPL["a_" + nm] = [w, (D, "                def = pipeline->nodes[i].nodeDef;\n"), (ND, "                def = n->nodeDef;\n")]
