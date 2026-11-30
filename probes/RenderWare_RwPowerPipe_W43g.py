"""Wave 43 (w5): fn_8049C1E0 (RxLockedPipeUnlock): the sort's loop counters."""
import itertools
SCORE = ["fn_8049C1E0"]
ORIG = open("build/t/sort_orig.c").read().replace("\r\n", "\n")
# the four loops' counter in the original are all `i`
LOOPS = [
    "    for (i = 0; i < pipeline->numNodes; node++, i++) {\n        if (node->nodeDef != NULL) {\n            node->topSortData",
    "    for (i = 0; i < pipeline->numNodes; i++, node++) {\n        if (node->nodeDef != NULL) {\n            RwUInt32 n",
    "    for (i = 0; i < pipeline->numNodes; i++) {\n        if (i != pipeline->entryPoint && pipeline->nodes[i]",
    "    for (i = 0; i < pipeline->numNodes; i++) {\n        if (pipeline->nodes[i].topSortData->word[0] != pipeline->nodes[i]",
]
for l in LOOPS:
    assert l in ORIG, l[:60]
DECL = "    RwDlTopSort sort;\n    RwDlPipelineNode *node;\n    RwUInt32 i;\n"
assert DECL in ORIG
REPL = {}
for combo in ("iijj", "iiji", "ijii", "iiij", "ijkk", "ijjj", "iijk", "ijij", "jjii"):
    text = ORIG
    for l, c in zip(LOOPS, combo):
        if c != "i":
            new = l.replace("(i = 0; i < pipeline->numNodes; node++, i++)", "(%s = 0; %s < pipeline->numNodes; node++, %s++)" % (c, c, c))
            new = new.replace("(i = 0; i < pipeline->numNodes; i++, node++)", "(%s = 0; %s < pipeline->numNodes; %s++, node++)" % (c, c, c))
            new = new.replace("(i = 0; i < pipeline->numNodes; i++)", "(%s = 0; %s < pipeline->numNodes; %s++)" % (c, c, c))
            new = new.replace("if (i != pipeline->entryPoint && pipeline->nodes[i]", "if (%s != pipeline->entryPoint && pipeline->nodes[%s]" % (c, c))
            new = new.replace("pipeline->nodes[i].topSortData->word[0] != pipeline->nodes[i]", "pipeline->nodes[%s].topSortData->word[0] != pipeline->nodes[%s]" % (c, c))
            text = text.replace(l, new)
    # loop 4's body second index
    if combo[3] != "i":
        text = text.replace("!= pipeline->nodes[%s].topSortData->word[1]" % "i", "!= pipeline->nodes[%s].topSortData->word[1]" % combo[3])
    used = sorted(set(combo))
    for order in itertools.permutations(used):
        decl = "    RwDlTopSort sort;\n    RwDlPipelineNode *node;\n" + "".join("    RwUInt32 %s;\n" % c for c in order)
        REPL[combo + "_" + "".join(order)] = [(ORIG, text.replace(DECL, decl))]
