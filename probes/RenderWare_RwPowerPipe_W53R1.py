"""Wave 53 (R1): fn_8049C1E0 under '#pragma opt_lifetimes off' (retail adds blockSize into the
temporary size's own register: one node for the later webs), the loop sum as a variable of its own."""
SCORE = ["fn_8049C1E0"]
HEAD = "RwDlPipeline *fn_8049C1E0(RwDlPipeline *pipeline) {\n"
TAIL = "fail:\n    fn_8049BA30(pipeline, pipeline);\n    return NULL;\n}\n"
LO = [(HEAD, "#pragma opt_lifetimes off\n" + HEAD), (TAIL, TAIL + "#pragma opt_lifetimes reset\n")]
CMP = "            size = lockSize;\n            if (tempSize + blockSize > lockSize) size = tempSize + blockSize;\n"
CMPA = "            tempSize += blockSize;\n            size = lockSize;\n            if (tempSize > lockSize) size = tempSize;\n"
T0 = "            tempSize = pipeline->numNodes * sizeof(RwDlPipelineNode);\n"
LOOP = "                tempSize += pipeline->nodes->numOutputs * sizeof(RwUInt32);\n"
M1 = "            tempSize = max * sizeof(RwDlTopSortData) + tempSize;\n"
DECL = "            RwUInt32 tempSize;\n"
SEP = [(DECL, DECL + "            RwUInt32 nodeSize;\n"), (T0, T0.replace("tempSize", "nodeSize")),
       (LOOP, LOOP.replace("tempSize", "nodeSize")), (M1, "            tempSize = max * sizeof(RwDlTopSortData) + nodeSize;\n")]
SEPb = [(DECL, "            RwUInt32 nodeSize;\n" + DECL), (T0, T0.replace("tempSize", "nodeSize")),
       (LOOP, LOOP.replace("tempSize", "nodeSize")), (M1, "            tempSize = max * sizeof(RwDlTopSortData) + nodeSize;\n")]
REPL = {
 "lo": LO,
 "lo_a": LO + [(CMP, CMPA)],
 "lo_sep": LO + SEP,
 "lo_sep_a": LO + SEP + [(CMP, CMPA)],
 "lo_sepb_a": LO + SEPb + [(CMP, CMPA)],
 "sep_a": SEP + [(CMP, CMPA)],
}
