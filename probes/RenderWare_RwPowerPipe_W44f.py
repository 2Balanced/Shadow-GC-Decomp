"""Wave 44 (w5): fn_8049BC4C: the outputs pointer walked by the fill loop (retail computes it into
the register the loop walks) and the grouping of the sort data's address."""
import itertools
SCORE = ["fn_8049BC4C"]
O = """        outputs = (RwUInt32 *)(pipeline->nodes + RW_PIPE_GLOBAL(RwUInt32, 0x38)) + pipeline->numNodes * 32;
        node->outputs = outputs;
        node->numOutputs = numOutputs;
        for (i = 0; i < node->numOutputs; i++) outputs[i] = (RwUInt32)-1;
"""
S = """        sort = (RwDlTopSortData *)((RwUInt32 *)(pipeline->nodes + RW_PIPE_GLOBAL(RwUInt32, 0x38)) +
                                   RW_PIPE_GLOBAL(RwUInt32, 0x38) * 32) + pipeline->numNodes;
"""
E = "(RwUInt32 *)(pipeline->nodes + RW_PIPE_GLOBAL(RwUInt32, 0x38)) + pipeline->numNodes * 32"
OA = {
 "0": O,
 "w": "        outputs = %s;\n        node->outputs = outputs;\n        node->numOutputs = numOutputs;\n        for (i = 0; i < node->numOutputs; i++) *outputs++ = (RwUInt32)-1;\n" % E,
 "w2": "        outputs = %s;\n        node->outputs = outputs;\n        node->numOutputs = numOutputs;\n        for (i = 0; i < node->numOutputs; i++) {\n            *outputs = (RwUInt32)-1;\n            outputs++;\n        }\n" % E,
 "d": "        node->outputs = %s;\n        node->numOutputs = numOutputs;\n        outputs = node->outputs;\n        for (i = 0; i < node->numOutputs; i++) *outputs++ = (RwUInt32)-1;\n" % E,
 "n": "        node->outputs = %s;\n        node->numOutputs = numOutputs;\n        for (i = 0; i < node->numOutputs; i++) node->outputs[i] = (RwUInt32)-1;\n" % E,
 "a": "        node->outputs = outputs = %s;\n        node->numOutputs = numOutputs;\n        for (i = 0; i < node->numOutputs; i++) *outputs++ = (RwUInt32)-1;\n" % E,
}
B = "(RwUInt32 *)(pipeline->nodes + RW_PIPE_GLOBAL(RwUInt32, 0x38))"
SA = {
 "0": S,
 "g": "        sort = (RwDlTopSortData *)((u8 *)(pipeline->nodes + RW_PIPE_GLOBAL(RwUInt32, 0x38)) +\n                                   (RW_PIPE_GLOBAL(RwUInt32, 0x38) * 32 * sizeof(RwUInt32) + pipeline->numNodes * sizeof(RwDlTopSortData)));\n",
 "h": "        sort = (RwDlTopSortData *)(%s + RW_PIPE_GLOBAL(RwUInt32, 0x38) * 32);\n        sort += pipeline->numNodes;\n" % B,
 "i": "        sort = &((RwDlTopSortData *)(%s + RW_PIPE_GLOBAL(RwUInt32, 0x38) * 32))[pipeline->numNodes];\n" % B,
}
REPL = {}
for (ok, ov), (sk, sv) in itertools.product(OA.items(), SA.items()):
    if ok == "0" and sk == "0":
        continue
    REPL["%s_%s" % (ok, sk)] = ([(O, ov)] if ok != "0" else []) + ([(S, sv)] if sk != "0" else [])
