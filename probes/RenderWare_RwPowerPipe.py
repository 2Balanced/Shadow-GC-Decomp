# Wave 42 tables, built from the unit's source as it stood when each round ran; once a winning
# shape was adopted the anchors of the earlier rounds may be gone, and those variants then
# compile the current source unchanged.
# RwPowerPipe.c probes (wave 42).  fn_8049D0D0 (RxLockedPipeAddFragment): retail's saved registers
# from r31: the first new node's index, the count, the counter, the previous node.
import itertools as _it
SYMBOLS = {"fn_8049D0D0": "RwDlPipeline *fn_8049D0D0(RwDlPipeline *pipeline, RwUInt32 *firstIndex, RwDlNodeDefinition *nodeDef,\n                          ...) {"}
_TPL = r"""
    if (pipeline != NULL && pipeline->locked) {
        RwDlVaList va;
        RwDlNodeDefinition *def;
DECLS
        numNodes = 0;
        RW_VA_START(va, nodeDef);
        for (def = nodeDef; def != NULL; def = RW_VA_ARG(va, RwDlNodeDefinition *)) {
            numNodes++;
        }
        if (numNodes != 0) {
            prev = NULL;
            first = pipeline->numNodes;
            if (first + numNodes > RW_PIPE_GLOBAL(RwUInt32, 0x38)) {
                RW_ERROR(0x2A);
                return NULL;
            }
            RW_VA_START(va, nodeDef);
            for (n = 0, def = nodeDef; def != NULL; def = RW_VA_ARG(va, RwDlNodeDefinition *)) {
                RwDlPipelineNode *node = &pipeline->nodes[first + n];
                if (!fn_8049BC4C(pipeline, node, def)) break;
                if (prev != NULL && fn_8049D368(pipeline, RwDlNodeOutput(prev, 0), RwDlNodeInput(node)) == NULL) {
                    fn_8049B350(node, pipeline);
                    break;
                }
                prev = node;
                n++;
            }
            if (n == numNodes) {
                if (firstIndex != NULL) *firstIndex = first;
                return pipeline;
            }
            while (n--) {
                fn_8049B350(&pipeline->nodes[n + first], pipeline);
            }
        }
    } else if (pipeline == NULL) {
        RW_ERROR(0x80000016);
    } else {
        RW_ERROR(0x34);
    }
    return NULL;
"""
_D = {"first": "        RwUInt32 first;\n", "numNodes": "        RwUInt32 numNodes;\n", "n": "        RwUInt32 n;\n",
      "prev": "        RwDlPipelineNode *prev;\n"}
BODIES = {"fn_8049D0D0": {}}
for _p in _it.permutations(["first", "numNodes", "n", "prev"]):
    BODIES["fn_8049D0D0"]["af_" + "_".join(x[:2] for x in _p)] = _TPL.replace("DECLS\n", "".join(_D[x] for x in _p))

# fn_8049BA30: one signed counter for all three loops; the node block's pointers declared in turn
SYMBOLS["fn_8049BA30"] = "RwBool fn_8049BA30(RwDlPipeline *dst, RwDlPipeline *src) {"
_BA = r"""
DECLS
    if (dst != src) {
        for (i = src->numNodes - 1; i >= 0; i--) {
            memcpy(&dst->nodes[i], &src->nodes[i], sizeof(RwDlPipelineNode));
            dst->nodes[i].slotClusterRefs = NULL;
            dst->nodes[i].slotsContinue = NULL;
            dst->nodes[i].privateData = NULL;
            dst->nodes[i].inputToClusterSlot = NULL;
            if (dst->nodes[i].initializationDataSize != 0) {
                dst->nodes[i].initializationData =
                    lbl_805F15B4->malloc(dst->nodes[i].initializationDataSize, 0x30409);
                if (dst->nodes[i].initializationData == NULL) {
                    RW_ERROR_STRING(0x80000013, dst->nodes[i].initializationDataSize);
                    return 0;
                }
                memcpy(dst->nodes[i].initializationData, src->nodes[i].initializationData,
                       dst->nodes[i].initializationDataSize);
            }
        }
        dst->numNodes = src->numNodes;
    }
    block = (RwUInt32 *)(dst->nodes + RW_PIPE_GLOBAL(RwUInt32, 0x38));
    i = src->numNodes - 1;
    outputs = block + i * 32;
    for (; i >= 0; i--) {
        dst->nodes[i].outputs = outputs;
        if (src->nodes[i].outputs != NULL) {
            memcpy(dst->nodes[i].outputs, src->nodes[i].outputs, 32 * sizeof(RwUInt32));
        }
        outputs -= 32;
    }
    sort = (RwDlTopSortData *)(block + RW_PIPE_GLOBAL(RwUInt32, 0x38) * 32);
    for (i = 0; i < src->numNodes; i++) {
        sort->word[0] = 0;
        sort->word[1] = 0;
        sort->word[2] = 0;
        dst->nodes[i].topSortData = sort;
        sort++;
    }
    return 1;
"""
_DB = {"i": "    RwInt32 i;\n", "block": "    RwUInt32 *block;\n", "outputs": "    RwUInt32 *outputs;\n",
       "sort": "    RwDlTopSortData *sort;\n"}
BODIES["fn_8049BA30"] = {}
for _p in _it.permutations(["i", "block", "outputs", "sort"]):
    BODIES["fn_8049BA30"]["ba_" + "_".join(x[:2] for x in _p)] = _BA.replace("DECLS\n", "".join(_DB[x] for x in _p))

XTRA = {"fn_8049BA30": r"""
static inline void RwDlPipelineSetOutputsA(RwDlPipeline *dst, RwDlPipeline *src) {
    RwUInt32 *block = (RwUInt32 *)(dst->nodes + RW_PIPE_GLOBAL(RwUInt32, 0x38));
    RwInt32 i = src->numNodes - 1;
    RwUInt32 *outputs = block + i * 32;
    RwDlTopSortData *sort;
    for (; i >= 0; i--) {
        dst->nodes[i].outputs = outputs;
        if (src->nodes[i].outputs != NULL) {
            memcpy(dst->nodes[i].outputs, src->nodes[i].outputs, 32 * sizeof(RwUInt32));
        }
        outputs -= 32;
    }
    sort = (RwDlTopSortData *)(block + RW_PIPE_GLOBAL(RwUInt32, 0x38) * 32);
    for (i = 0; i < src->numNodes; i++) {
        sort->word[0] = 0;
        sort->word[1] = 0;
        sort->word[2] = 0;
        dst->nodes[i].topSortData = sort;
        sort++;
    }
}

static inline void RwDlPipelineSetSortA(RwDlPipeline *dst, RwDlPipeline *src, RwUInt32 *block) {
    RwDlTopSortData *sort = (RwDlTopSortData *)(block + RW_PIPE_GLOBAL(RwUInt32, 0x38) * 32);
    RwInt32 i;
    for (i = 0; i < src->numNodes; i++) {
        sort->word[0] = 0;
        sort->word[1] = 0;
        sort->word[2] = 0;
        dst->nodes[i].topSortData = sort;
        sort++;
    }
}
"""}
_part1 = _BA[:_BA.index("    block = (RwUInt32 *)(dst->nodes")]
BODIES["fn_8049BA30"]["ba_inlA"] = _part1.replace("DECLS\n", "    RwInt32 i;\n") + "    RwDlPipelineSetOutputsA(dst, src);\n    return 1;\n"
_b2 = BODIES["fn_8049BA30"]["ba_bl_ou_i_so"]
_s3 = _b2[_b2.index("    sort = (RwDlTopSortData *)"):_b2.index("    return 1;\n")]
BODIES["fn_8049BA30"]["ba_inlSort"] = _b2.replace(_s3, "    RwDlPipelineSetSortA(dst, src, block);\n")

_INL = r"""
static inline void RwDlPipelineSetOutputsNAME(RwDlPipeline *dst, RwDlPipeline *src) {
DECLS
    block = (RwUInt32 *)(dst->nodes + RW_PIPE_GLOBAL(RwUInt32, 0x38));
    i = src->numNodes - 1;
    outputs = block + i * 32;
    for (; i >= 0; i--) {
        dst->nodes[i].outputs = outputs;
        if (src->nodes[i].outputs != NULL) {
            memcpy(dst->nodes[i].outputs, src->nodes[i].outputs, 32 * sizeof(RwUInt32));
        }
        outputs -= 32;
    }
    sort = (RwDlTopSortData *)(block + RW_PIPE_GLOBAL(RwUInt32, 0x38) * 32);
    for (i = 0; i < src->numNodes; i++) {
        sort->word[0] = 0;
        sort->word[1] = 0;
        sort->word[2] = 0;
        dst->nodes[i].topSortData = sort;
        sort++;
    }
}
"""
for _k, _p in enumerate(_it.permutations(["i", "block", "outputs", "sort"])):
    XTRA["fn_8049BA30"] += _INL.replace("NAME", "P%d" % _k).replace("DECLS\n", "".join(_DB[x] for x in _p))
    BODIES["fn_8049BA30"]["bi_" + "_".join(x[:2] for x in _p)] = _part1.replace("DECLS\n", "    RwInt32 i;\n") + "    RwDlPipelineSetOutputsP%d(dst, src);\n    return 1;\n" % _k

# fn_8049B350 (node destroy)
SYMBOLS["fn_8049B350"] = "RwDlPipelineNode *fn_8049B350(RwDlPipelineNode *node, RwDlPipeline *pipeline) {"
_src = open(__file__.replace("probes", "src").replace("RenderWare_RwPowerPipe.py", "RenderWare/RwPowerPipe.c"), encoding="utf-8").read().replace("\r\n", "\n")
def _body(sym):
    a = _src.index(SYMBOLS[sym])
    i = _src.index("{", a + len(SYMBOLS[sym]) - 1)
    d = 0
    for k in range(i, len(_src)):
        if _src[k] == "{": d += 1
        elif _src[k] == "}":
            d -= 1
            if d == 0: return _src[i + 1:k]
_B350 = _body("fn_8049B350")
_loops_old = _B350[_B350.index("        index = node - pipeline->nodes;\n"):_B350.index("            for (i = index; i < pipeline->numNodes - 1; i++) {\n                memcpy(&pipeline->nodes[i]")]
_loops_new = """        index = node - pipeline->nodes;
        if (index < pipeline->numNodes - 1) {
            RwUInt32 i;
            RwUInt32 *dst = (RwUInt32 *)(pipeline->nodes + RW_PIPE_GLOBAL(RwUInt32, 0x38)) + index * 32;
            RwUInt32 *src = dst + 32;
            RwDlTopSortData *sortDst;
            RwDlTopSortData *sortSrc;
            for (i = index; i < pipeline->numNodes - 1; i++) {
                memcpy(dst, src, 32 * sizeof(RwUInt32));
                dst = src;
                src += 32;
            }
            sortDst = (RwDlTopSortData *)((RwUInt32 *)(pipeline->nodes + RW_PIPE_GLOBAL(RwUInt32, 0x38)) +
                                          RW_PIPE_GLOBAL(RwUInt32, 0x38) * 32);
            sortSrc = sortDst + 1;
            for (i = index; i < pipeline->numNodes - 1; i++) {
                memcpy(sortDst, sortSrc, sizeof(RwDlTopSortData));
                sortDst = sortSrc;
                sortSrc++;
            }
"""
BODIES["fn_8049B350"] = {
    "ds": _B350.replace(_loops_old, _loops_new),
}
_ds = BODIES["fn_8049B350"]["ds"]
BODIES["fn_8049B350"]["ds_tmp"] = _ds.replace("        RwUInt32 index;\n", "        RwUInt32 index;\n        RwUInt32 nodeIndex;\n").replace(
    "        index = node - pipeline->nodes;\n        if (index < pipeline->numNodes - 1) {\n",
    "        nodeIndex = node - pipeline->nodes;\n        if (nodeIndex < pipeline->numNodes - 1) {\n            index = nodeIndex;\n").replace("for (i = index; i < pipeline->numNodes - 1; i++) {\n                memcpy(dst", "for (i = nodeIndex; i < pipeline->numNodes - 1; i++) {\n                memcpy(dst").replace(") + index * 32;", ") + nodeIndex * 32;")

_ifo = "        index = node - pipeline->nodes;\n        if (index < pipeline->numNodes - 1) {\n"
if not (_ifo in _ds):
    pass
BODIES["fn_8049B350"]["ds_a"] = _ds.replace(_ifo, "        if ((index = node - pipeline->nodes) < pipeline->numNodes - 1) {\n")
_b = _ds.replace("        RwUInt32 index;\n", "        RwUInt32 index;\n        RwUInt32 nodeIndex;\n").replace(_ifo, "        nodeIndex = node - pipeline->nodes;\n        if (nodeIndex < pipeline->numNodes - 1) {\n")
_b = _b.replace("            RwDlTopSortData *sortSrc;\n", "            RwDlTopSortData *sortSrc;\n            index = nodeIndex;\n", 1)
BODIES["fn_8049B350"]["ds_b"] = _b
BODIES["fn_8049B350"]["ds_b2"] = _b.replace("for (i = index; i < pipeline->numNodes - 1; i++) {\n                memcpy(dst", "for (i = nodeIndex; i < pipeline->numNodes - 1; i++) {\n                memcpy(dst").replace(") + index * 32;", ") + nodeIndex * 32;")
XTRA["fn_8049B350"] = "static inline RwUInt32 RwDlNodeIndexOf(RwDlPipeline *pipeline, RwDlPipelineNode *node) {\n    return node - pipeline->nodes;\n}\n\n"
BODIES["fn_8049B350"]["ds_c"] = _ds.replace("        index = node - pipeline->nodes;\n", "        index = RwDlNodeIndexOf(pipeline, node);\n")

_fix_old = _ds[_ds.index("            for (i = 0; i < pipeline->numNodes - 1; i++) {\n                RwUInt32 j;"):]
_fix_old = _fix_old[:_fix_old.index("            }\n        }\n    }\n    pipeline->numNodes--;")]
_fix_old = _fix_old + "            }\n"
if not (_fix_old in _ds):
    pass
XTRA["fn_8049B350"] += r"""
/* Renumbers the outputs of a pipeline's nodes after node `index` has gone. */
static inline void RwDlPipelineRenumberOutputs(RwDlPipeline *pipeline, RwUInt32 index) {
    RwUInt32 i;
    for (i = 0; i < pipeline->numNodes - 1; i++) {
        RwUInt32 j;
        for (j = 0; j < pipeline->nodes[i].numOutputs; j++) {
            RwUInt32 out = pipeline->nodes[i].outputs[j];
            if (out >= index) {
                if (index == out) {
                    pipeline->nodes[i].outputs[j] = (RwUInt32)-1;
                } else {
                    pipeline->nodes[i].outputs[j] = out - 1;
                }
            }
        }
    }
}

/* Moves the nodes, outputs and sort data behind node `index` of a pipeline down a place. */
static inline void RwDlPipelineCloseGap(RwDlPipeline *pipeline, RwUInt32 index) {
    RwUInt32 i;
    RwUInt32 *dst = (RwUInt32 *)(pipeline->nodes + RW_PIPE_GLOBAL(RwUInt32, 0x38)) + index * 32;
    RwUInt32 *src = dst + 32;
    RwDlTopSortData *sortDst;
    RwDlTopSortData *sortSrc;
    for (i = index; i < pipeline->numNodes - 1; i++) {
        memcpy(dst, src, 32 * sizeof(RwUInt32));
        dst = src;
        src += 32;
    }
    sortDst = (RwDlTopSortData *)((RwUInt32 *)(pipeline->nodes + RW_PIPE_GLOBAL(RwUInt32, 0x38)) +
                                  RW_PIPE_GLOBAL(RwUInt32, 0x38) * 32);
    sortSrc = sortDst + 1;
    for (i = index; i < pipeline->numNodes - 1; i++) {
        memcpy(sortDst, sortSrc, sizeof(RwDlTopSortData));
        sortDst = sortSrc;
        sortSrc++;
    }
    for (i = index; i < pipeline->numNodes - 1; i++) {
        memcpy(&pipeline->nodes[i], &pipeline->nodes[i + 1], sizeof(RwDlPipelineNode));
        pipeline->nodes[i].outputs -= 32;
        pipeline->nodes[i].topSortData--;
    }
    RwDlPipelineRenumberOutputs(pipeline, index);
}
"""
BODIES["fn_8049B350"]["ds_fixfn"] = _ds.replace(_fix_old, "            RwDlPipelineRenumberOutputs(pipeline, index);\n")
_gap_old = _ds[_ds.index("        if (index < pipeline->numNodes - 1) {\n"):_ds.index("    pipeline->numNodes--;")]
BODIES["fn_8049B350"]["ds_gapfn"] = _ds.replace(_gap_old, "        if (index < pipeline->numNodes - 1) {\n            RwDlPipelineCloseGap(pipeline, index);\n        }\n    }\n")

# fn_8049CCB8 (RxPipelineLock)
SYMBOLS["fn_8049CCB8"] = "RwDlPipeline *fn_8049CCB8(RwDlPipeline *pipeline) {"
_src = open(__file__.replace("probes", "src").replace("RenderWare_RwPowerPipe.py", "RenderWare/RwPowerPipe.c"), encoding="utf-8").read().replace("\r\n", "\n")
_BL = _body("fn_8049CCB8")
XTRA["fn_8049CCB8"] = r"""
static inline RwUInt32 RwDlNodeDataSize2(RwUInt32 maxNodes) {
    return maxNodes * sizeof(RwDlTopSortData) + maxNodes * 32 * sizeof(RwUInt32);
}
"""
_sz = "        RwUInt32 size = max * sizeof(RwDlPipelineNode) + RwDlNodeDataSize(max);\n"
if not (_sz in _BL):
    pass
_nd = "        if (pipeline->nodes != NULL) {\n            RwDlNodeDefinition *nodeDef;\n            RwUInt32 i;\n"
if not (_nd in _BL):
    pass
BODIES["fn_8049CCB8"] = {
    "lk_swap": _BL.replace(_sz, "        RwUInt32 size = RwDlNodeDataSize(max) + max * sizeof(RwDlPipelineNode);\n"),
    "lk_in2": _BL.replace(_sz, "        RwUInt32 size = max * sizeof(RwDlPipelineNode) + RwDlNodeDataSize2(max);\n"),
    "lk_plain": _BL.replace(_sz, "        RwUInt32 size = max * sizeof(RwDlPipelineNode) + max * 32 * sizeof(RwUInt32) + max * sizeof(RwDlTopSortData);\n"),
    "lk_plain2": _BL.replace(_sz, "        RwUInt32 size = max * sizeof(RwDlPipelineNode) + (max * 32 * sizeof(RwUInt32) + max * sizeof(RwDlTopSortData));\n"),
    "lk_ndTop": _BL.replace(_nd, "        if (pipeline->nodes != NULL) {\n            RwUInt32 i;\n").replace("    if (!pipeline->locked) {\n", "    RwDlNodeDefinition *nodeDef;\n    if (!pipeline->locked) {\n"),
    "lk_ndTop2": _BL.replace(_nd, "        if (pipeline->nodes != NULL) {\n            RwUInt32 i;\n").replace("        RwUInt32 max = ", "        RwDlNodeDefinition *nodeDef;\n        RwUInt32 max = "),
}

_BP = BODIES["fn_8049CCB8"]["lk_plain"]
_loopblk = _BP[_BP.index(_nd):_BP.index("                nodeDef = pipeline->nodes[i].nodeDef;\n")]
_V = {
    "lp_body": ("", "        if (pipeline->nodes != NULL) {\n            RwUInt32 i;\n            for (i = 0; i < pipeline->numNodes; i++) {\n                RwDlNodeDefinition *nodeDef;\n"),
    "lp_iTopNdBlk": ("    RwUInt32 i;\n", "        if (pipeline->nodes != NULL) {\n            RwDlNodeDefinition *nodeDef;\n            for (i = 0; i < pipeline->numNodes; i++) {\n"),
    "lp_bothTop": ("    RwUInt32 i;\n    RwDlNodeDefinition *nodeDef;\n", "        if (pipeline->nodes != NULL) {\n            for (i = 0; i < pipeline->numNodes; i++) {\n"),
    "lp_bothTop2": ("    RwDlNodeDefinition *nodeDef;\n    RwUInt32 i;\n", "        if (pipeline->nodes != NULL) {\n            for (i = 0; i < pipeline->numNodes; i++) {\n"),
    "lp_iTopNdBody": ("    RwUInt32 i;\n", "        if (pipeline->nodes != NULL) {\n            for (i = 0; i < pipeline->numNodes; i++) {\n                RwDlNodeDefinition *nodeDef;\n"),
}
for _k, (_top, _blk) in _V.items():
    BODIES["fn_8049CCB8"][_k] = _BP.replace(_loopblk, _blk).replace("    if (!pipeline->locked) {\n", _top + "    if (!pipeline->locked) {\n", 1)
