"""Wave 44 (w5): fn_8049BC4C round 2: the outputs and sort addresses in two steps each."""
import itertools, os
exec(open(os.path.join(os.path.dirname(__file__), "RenderWare_RwPowerPipe_W44f.py")).read().split("OA = {")[0])
B = "(RwUInt32 *)(pipeline->nodes + RW_PIPE_GLOBAL(RwUInt32, 0x38))"
L = "        node->outputs = outputs;\n        node->numOutputs = numOutputs;\n        for (i = 0; i < node->numOutputs; i++) {\n            *outputs = (RwUInt32)-1;\n            outputs++;\n        }\n"
OA = {
 "p": "        outputs = %s;\n        outputs += pipeline->numNodes * 32;\n" % B + L,
 "q": "        outputs = (RwUInt32 *)((u8 *)(pipeline->nodes + RW_PIPE_GLOBAL(RwUInt32, 0x38)) + pipeline->numNodes * 32 * sizeof(RwUInt32));\n" + L,
 "r": "        outputs = &(%s)[pipeline->numNodes * 32];\n" % B + L,
}
M = "RW_PIPE_GLOBAL(RwUInt32, 0x38)"
SA = {
 "h": "        sort = (RwDlTopSortData *)(%s + %s * 32);\n        sort += pipeline->numNodes;\n" % (B, M),
 "g": "        sort = (RwDlTopSortData *)((u8 *)(pipeline->nodes + %s) +\n                                   (%s * 32 * sizeof(RwUInt32) + pipeline->numNodes * sizeof(RwDlTopSortData)));\n" % (M, M),
 "j": "        sort = (RwDlTopSortData *)((u8 *)(pipeline->nodes + %s) + (pipeline->numNodes * sizeof(RwDlTopSortData) + %s * 32 * sizeof(RwUInt32)));\n" % (M, M),
 "k": "        sort = (RwDlTopSortData *)(pipeline->nodes + %s);\n        sort = (RwDlTopSortData *)((u8 *)sort + %s * 32 * sizeof(RwUInt32) + pipeline->numNodes * sizeof(RwDlTopSortData));\n" % (M, M),
 "l": "        sort = (RwDlTopSortData *)((RwUInt32 *)(pipeline->nodes + %s) + %s * 32);\n        sort = &sort[pipeline->numNodes];\n" % (M, M),
}
REPL = {}
for (ok, ov), (sk, sv) in itertools.product(OA.items(), SA.items()):
    REPL["%s_%s" % (ok, sk)] = [(O, ov), (S, sv)]
