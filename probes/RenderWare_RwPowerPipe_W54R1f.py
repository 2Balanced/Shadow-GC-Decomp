"""Wave 54 (R1): fn_8049C1E0: colsim --greedy (want = retail's 7 nodes, saved registers kept) says
the block-size loop's node definition (v39, a block local) renumbered above the temporary size's
later web (v44) leaves 2 wrong: the definition as an inline's result or an expansion local."""
SCORE = ["fn_8049C1E0"]
ANCH = "RwDlPipeline *fn_8049C1E0(RwDlPipeline *pipeline) {\n"
D = "                RwDlNodeDefinition *def = pipeline->nodes[i].nodeDef;\n"
G1 = ("static inline RwDlNodeDefinition *RwDlNodeDef(RwDlPipeline *pipeline, RwInt32 i) {\n"
      "    return pipeline->nodes[i].nodeDef;\n}\n\n")
G2 = ("static inline RwDlNodeDefinition *RwDlNodeDef(RwDlPipelineNode *node) {\n"
      "    return node->nodeDef;\n}\n\n")
LOOP = """            for (i = 0; i < pipeline->numNodes; i++) {
                RwDlNodeDefinition *def = pipeline->nodes[i].nodeDef;
                if (def->pipelineNodePrivateDataSize != 0) {
                    blockSize += def->pipelineNodePrivateDataSize;
                }
                blockSize += def->numClustersOfInterest * sizeof(RwUInt32);
            }
"""
IL = ("static inline RwUInt32 RwDlNodeDataSizes(RwDlPipeline *pipeline, RwUInt32 size) {\n"
      "    RwInt32 k;\n    for (k = 0; k < pipeline->numNodes; k++) {\n"
      "        RwDlNodeDefinition *def = pipeline->nodes[k].nodeDef;\n"
      "        if (def->pipelineNodePrivateDataSize != 0) {\n            size += def->pipelineNodePrivateDataSize;\n        }\n"
      "        size += def->numClustersOfInterest * sizeof(RwUInt32);\n    }\n    return size;\n}\n\n")
IL2 = IL.replace("RwDlPipeline *pipeline, RwUInt32 size", "RwDlPipeline *pipeline, RwUInt32 *size").replace("size +=", "*size +=").replace("    return size;\n", "").replace("static inline RwUInt32", "static inline void")
IL3 = ("static inline void RwDlNodeDataSizes(RwDlPipeline *pipeline, RwUInt32 *size, RwInt32 *pi) {\n"
      "    for (*pi = 0; *pi < pipeline->numNodes; (*pi)++) {\n"
      "        RwDlNodeDefinition *def = pipeline->nodes[*pi].nodeDef;\n"
      "        if (def->pipelineNodePrivateDataSize != 0) {\n            *size += def->pipelineNodePrivateDataSize;\n        }\n"
      "        *size += def->numClustersOfInterest * sizeof(RwUInt32);\n    }\n}\n\n")
REPL = {
 "g1": [(ANCH, G1 + ANCH), (D, "                RwDlNodeDefinition *def = RwDlNodeDef(pipeline, i);\n")],
 "g2": [(ANCH, G2 + ANCH), (D, "                RwDlNodeDefinition *def = RwDlNodeDef(&pipeline->nodes[i]);\n")],
 "il": [(ANCH, IL + ANCH), (LOOP, "            blockSize = RwDlNodeDataSizes(pipeline, blockSize);\n")],
 "il2": [(ANCH, IL2 + ANCH), (LOOP, "            RwDlNodeDataSizes(pipeline, &blockSize);\n")],
 "il3": [(ANCH, IL3 + ANCH), (LOOP, "            RwDlNodeDataSizes(pipeline, &blockSize, &i);\n")],
 "fs": [(D, "                def = pipeline->nodes[i].nodeDef;\n"), ("            RwUInt32 sortSize;\n", "            RwUInt32 sortSize;\n            RwDlNodeDefinition *def;\n")],
 "fs0": [(D, "                def = pipeline->nodes[i].nodeDef;\n"), ("            RwDlTopSortData *sortDst;\n", "            RwDlNodeDefinition *def;\n            RwDlTopSortData *sortDst;\n")],
}
G3 = G1.replace("(RwDlPipeline *pipeline", "(const RwDlPipeline *pipeline")
G4 = G1.replace("RwInt32 i)", "RwUInt32 i)")
G5 = ("static inline RwDlPipelineNode *RwDlNodeAt(RwDlPipeline *pipeline, RwInt32 i) {\n"
      "    return &pipeline->nodes[i];\n}\n\n")
G6 = ("static inline RwDlNodeDefinition *RwDlNodeDef(RwDlPipelineNode *nodes, RwInt32 i) {\n"
      "    return nodes[i].nodeDef;\n}\n\n")
CALLD = "                RwDlNodeDefinition *def = RwDlNodeDef(pipeline, i);\n"
REPL.update({
 "g3": [(ANCH, G3 + ANCH), (D, CALLD)],
 "g4": [(ANCH, G4 + ANCH), (D, CALLD)],
 "g5": [(ANCH, G5 + ANCH), (D, "                RwDlNodeDefinition *def = RwDlNodeAt(pipeline, i)->nodeDef;\n")],
 "g6": [(ANCH, G6 + ANCH), (D, "                RwDlNodeDefinition *def = RwDlNodeDef(pipeline->nodes, i);\n")],
 "g1c": [(ANCH, G1 + ANCH), (D, "                RwDlNodeDefinition *const def = RwDlNodeDef(pipeline, i);\n")],
})
# the getter's expansion renumbered by later expansions (later expansions are numbered lower)
ND = "                RwDlNodeDefinition *def = n->nodeDef;\n"
G7 = ("static inline RwDlNodeDefinition *RwDlDefOf(RwDlPipelineNode *n) {\n    return n->nodeDef;\n}\n\n")
REPL.update({
 "g1n": [(ANCH, G1 + ANCH), (D, CALLD), (ND, "                RwDlNodeDefinition *def = RwDlNodeDef(pipeline, i);\n")],
 "g1m": [(ANCH, G1 + G7 + ANCH), (D, CALLD), (ND, "                RwDlNodeDefinition *def = RwDlDefOf(n);\n")],
})
# g1 under one scoped optimizer pragma each
END = "fail:\n    fn_8049BA30(pipeline, pipeline);\n    return NULL;\n}\n"
for _p, _v in (("opt_common_subs", "off"), ("opt_loop_invariants", "off"), ("opt_lifetimes", "off"),
               ("opt_dead_assignments", "off"), ("opt_propagation", "off"), ("opt_pointer_analysis", "on"),
               ("opt_strength_reduction", "off")):
    REPL["g1_" + _p] = [(ANCH, G1 + "#pragma %s %s\n" % (_p, _v) + ANCH), (D, CALLD),
                        (END, END + "#pragma %s reset\n" % _p)]
