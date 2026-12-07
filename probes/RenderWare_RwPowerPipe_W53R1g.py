"""Wave 53 (R1): fn_8049C1E0 on sortSize (33 rows): the first loop's counter (retail r8, the
unrolled remainder r10) and sortSize's declaration place."""
SCORE = ["fn_8049C1E0"]
L = "            for (i = 0; i < pipeline->numNodes; i++) {\n                tempSize += pipeline->nodes->numOutputs * sizeof(RwUInt32);\n"
D = "            RwUInt32 sortSize;\n"
DI = "            RwInt32 i;\n"
REPL = {
 "k_u": [(DI, DI + "            RwUInt32 k;\n"), (L, L.replace("i = 0; i <", "k = 0; k <").replace("i++", "k++"))],
 "k_s": [(DI, DI + "            RwInt32 k;\n"), (L, L.replace("i = 0; i <", "k = 0; k <").replace("i++", "k++"))],
 "k_b": [(L, "            {\n            RwUInt32 k;\n" + L.replace("i = 0; i <", "k = 0; k <").replace("i++", "k++")), ("                tempSize += pipeline->nodes->numOutputs * sizeof(RwUInt32);\n            }\n", "                tempSize += pipeline->nodes->numOutputs * sizeof(RwUInt32);\n            }\n            }\n")],
 "k_top": [("            RwDlTopSortData *sortDst;\n", "            RwUInt32 k;\n            RwDlTopSortData *sortDst;\n"), (L, L.replace("i = 0; i <", "k = 0; k <").replace("i++", "k++"))],
 "sd_first": [(D, ""), ("            RwDlTopSortData *sortDst;\n", D + "            RwDlTopSortData *sortDst;\n")],
 "sd_mid": [(D, ""), ("            RwUInt32 max;\n", "            RwUInt32 max;\n" + D)],
}
