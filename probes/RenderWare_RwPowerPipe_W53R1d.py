"""Wave 53 (R1): fn_8049C1E0: retail adds `max * 12 + tempSize` with the product first
(add r7,r12,r9), GC/2.7 here the other way round: the first sum's operand order."""
SCORE = ["fn_8049C1E0"]
M1 = "            tempSize = max * sizeof(RwDlTopSortData) + tempSize;\n"
DECL = "            RwUInt32 tempSize;\n"
T0 = "            tempSize = pipeline->numNodes * sizeof(RwDlPipelineNode);\n"
LOOP = "                tempSize += pipeline->nodes->numOutputs * sizeof(RwUInt32);\n"
SEP = [(DECL, DECL + "            RwUInt32 nodeSize;\n"), (T0, T0.replace("tempSize", "nodeSize")),
       (LOOP, LOOP.replace("tempSize", "nodeSize"))]
REPL = {
 "a": [(M1, "            tempSize = tempSize + max * sizeof(RwDlTopSortData);\n")],
 "b": [(M1, "            tempSize += max * sizeof(RwDlTopSortData);\n")],
 "c": SEP + [(M1, "            tempSize = nodeSize + max * sizeof(RwDlTopSortData);\n")],
 "c2": SEP + [(M1, "            tempSize = max * sizeof(RwDlTopSortData) + nodeSize;\n")],
 "d": [(M1, "            tempSize = sizeof(RwDlTopSortData) * max + tempSize;\n")],
 "e": [(M1, "            tempSize = tempSize + sizeof(RwDlTopSortData) * max;\n")],
}
