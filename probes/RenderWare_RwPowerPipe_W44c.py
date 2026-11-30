"""Wave 44 (w5): fn_8049CCB8: the node offset of the lock loop as a variable of its own
(retail: counter r28, offset r29, definition r30)."""
import itertools
SCORE = ["fn_8049CCB8"]
OLD = """            RwDlNodeDefinition *nodeDef;
            RwUInt32 i;
            for (i = 0; i < pipeline->numNodes; i++) {
                nodeDef = pipeline->nodes[i].nodeDef;
                if ((RwDlPipelineNodeTerm)nodeDef->nodeMethods[4] != NULL) {
                    ((RwDlPipelineNodeTerm)nodeDef->nodeMethods[4])(&pipeline->nodes[i]);
                }
                if (--pipeline->nodes[i].nodeDef->inputPipesCnt == 0 &&
                    (RwDlNodeTerm)nodeDef->nodeMethods[2] != NULL) {
                    ((RwDlNodeTerm)nodeDef->nodeMethods[2])(pipeline->nodes[i].nodeDef);
                }
                pipeline->nodes[i].slotClusterRefs = NULL;
            }
"""
D = {"n": "            RwDlNodeDefinition *nodeDef;\n", "i": "            RwUInt32 i;\n", "o": "            RwUInt32 offset;\n"}
NODE = "((RwDlPipelineNode *)((u8 *)pipeline->nodes + offset))"
def body(order, init, step):
    return "".join(D[c] for c in order) + "            for (" + init + "; i < pipeline->numNodes; " + step + ") {\n" + """                nodeDef = NODE->nodeDef;
                if ((RwDlPipelineNodeTerm)nodeDef->nodeMethods[4] != NULL) {
                    ((RwDlPipelineNodeTerm)nodeDef->nodeMethods[4])(NODE);
                }
                if (--NODE->nodeDef->inputPipesCnt == 0 &&
                    (RwDlNodeTerm)nodeDef->nodeMethods[2] != NULL) {
                    ((RwDlNodeTerm)nodeDef->nodeMethods[2])(NODE->nodeDef);
                }
                NODE->slotClusterRefs = NULL;
            }
""".replace("NODE", NODE)
REPL = {}
for p in itertools.permutations("nio"):
    for ik, init in (("io", "i = 0, offset = 0"), ("oi", "offset = 0, i = 0")):
        for sk, step in (("io", "i++, offset += sizeof(RwDlPipelineNode)"), ("oi", "offset += sizeof(RwDlPipelineNode), i++")):
            REPL["%s_%s_%s" % ("".join(p), ik, sk)] = [(OLD, body(p, init, step))]
