"""Wave 54 (R1): fn_8049C1E0: the temporary size's later value as the result of an inline taking
its operand through a const pointer (wave 53's reverb lever)."""
SCORE = ["fn_8049C1E0"]
ANCH = "RwDlPipeline *fn_8049C1E0(RwDlPipeline *pipeline) {\n"
M1 = "            tempSize = sortSize + tempSize;\n"
S2 = """            tempSize = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +
                       pipeline->numNodes * numClusters * 16 + tempSize;
"""
F1 = ("static inline RwUInt32 RwDlChaseSize(const RwUInt32 *size, const RwDlPipeline *pipeline, RwUInt32 numClusters) {\n"
      "    return pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +\n"
      "           pipeline->numNodes * numClusters * 16 + *size;\n}\n\n")
F2 = ("static inline RwUInt32 RwDlChaseSize(const RwUInt32 *size, RwDlPipeline *pipeline, RwUInt32 numClusters) {\n"
      "    return pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +\n"
      "           pipeline->numNodes * numClusters * 16 + *size;\n}\n\n")
F3 = ("static inline RwUInt32 RwDlSortPlus(const RwUInt32 *sortSize, RwUInt32 size) {\n"
      "    return *sortSize + size;\n}\n\n")
F4 = ("static inline RwUInt32 RwDlChaseSize2(const RwUInt32 *size, const RwUInt32 *sortSize, RwDlPipeline *pipeline, RwUInt32 numClusters) {\n"
      "    RwUInt32 t = *sortSize + *size;\n"
      "    return pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +\n"
      "           pipeline->numNodes * numClusters * 16 + t;\n}\n\n")
C1 = "            tempSize = RwDlChaseSize(&tempSize, pipeline, numClusters);\n"
REPL = {
 "f1": [(ANCH, F1 + ANCH), (S2, C1)],
 "f2": [(ANCH, F2 + ANCH), (S2, C1)],
 "f3": [(ANCH, F3 + ANCH), (M1, "            tempSize = RwDlSortPlus(&sortSize, tempSize);\n")],
 "f13": [(ANCH, F1 + F3 + ANCH), (M1, "            tempSize = RwDlSortPlus(&sortSize, tempSize);\n"), (S2, C1)],
 "f4": [(ANCH, F4 + ANCH), (M1, ""), (S2, "            tempSize = RwDlChaseSize2(&tempSize, &sortSize, pipeline, numClusters);\n")],
}
F5 = ("static inline RwUInt32 RwDlChaseSize(const RwUInt32 *size, RwDlPipeline *pipeline, RwUInt32 numClusters) {\n"
      "    RwUInt32 t = *size;\n    t = pipeline->numNodes * 20 + pipeline->numNodes * numClusters * 36 +\n"
      "           pipeline->numNodes * numClusters * 16 + t;\n    return t;\n}\n\n")
F6 = ("static inline RwUInt32 RwDlChaseSize(const RwUInt32 *size, RwDlPipeline *pipeline, RwUInt32 numClusters) {\n"
      "    return pipeline->numNodes * 20 + (pipeline->numNodes * numClusters * 36 +\n"
      "           pipeline->numNodes * numClusters * 16 + *size);\n}\n\n")
F7 = ("static inline RwUInt32 RwDlChaseSize(const RwUInt32 *size, RwDlPipeline *pipeline, RwUInt32 numClusters) {\n"
      "    return pipeline->numNodes * 20 + ((pipeline->numNodes * numClusters * 36 +\n"
      "           pipeline->numNodes * numClusters * 16) + *size);\n}\n\n")
REPL.update({
 "f5": [(ANCH, F5 + ANCH), (S2, C1)],
 "f6": [(ANCH, F6 + ANCH), (S2, C1)],
 "f7": [(ANCH, F7 + ANCH), (S2, C1)],
})
