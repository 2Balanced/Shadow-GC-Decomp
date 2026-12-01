"""Wave 49 (r1): fn_8049B350's output walk: i = 0, ioff = i; joff from 0; ioff first in the sum."""
SCORE = ["fn_8049B350"]
OLD = """            for (ioff = 0, i = ioff; i < pipeline->numNodes - 1; ioff += sizeof(RwDlPipelineNode), i++) {
                for (j = 0; j < ((RwDlPipelineNode *)((RwUInt8 *)pipeline->nodes + ioff))->numOutputs; j++) {
                    out = ((RwDlPipelineNode *)((RwUInt8 *)pipeline->nodes + ioff))->outputs[j];
                    if (out >= index) {
                        if (index == out) {
                            ((RwDlPipelineNode *)((RwUInt8 *)pipeline->nodes + ioff))->outputs[j] = (RwUInt32)-1;
                        } else {
                            ((RwDlPipelineNode *)((RwUInt8 *)pipeline->nodes + ioff))->outputs[j] = out - 1;
                        }
                    }
                }
            }
"""
def body(init, jinit, node, outj):
    return ("""            for (%s; i < pipeline->numNodes - 1; ioff += sizeof(RwDlPipelineNode), i++) {
                for (%s; j < NODE->numOutputs; joff += sizeof(RwUInt32), j++) {
                    out = OUTJ;
                    if (out >= index) {
                        if (index == out) {
                            OUTJ = (RwUInt32)-1;
                        } else {
                            OUTJ = out - 1;
                        }
                    }
                }
            }
""" % (init, jinit)).replace("OUTJ", outj).replace("NODE", node)
NODES = {"n1": "((RwDlPipelineNode *)((RwUInt8 *)pipeline->nodes + ioff))",
         "n2": "((RwDlPipelineNode *)(ioff + (RwUInt8 *)pipeline->nodes))",
         "n3": "((RwDlPipelineNode *)&((RwUInt8 *)pipeline->nodes)[ioff])"}
OUTS = {"o1": "*(RwUInt32 *)((RwUInt8 *)NODE->outputs + joff)",
        "o2": "*(RwUInt32 *)(joff + (RwUInt8 *)NODE->outputs)"}
INITS = {"a": "i = 0, ioff = i", "b": "ioff = 0, i = ioff", "c": "i = 0, ioff = 0"}
JINITS = {"x": "j = 0, joff = 0", "y": "j = 0, joff = j", "z": "joff = 0, j = joff"}
REPL = {}
for ik, iv in INITS.items():
    for jk, jv in JINITS.items():
        for nk, nv in NODES.items():
            for ok, ov in OUTS.items():
                REPL["%s%s%s%s" % (ik, jk, nk, ok)] = [(OLD, body(iv, jv, nv, ov))]
REPL2 = {}
for k, v in REPL.items():
    if k[0] in "ab" and k[-2:] == "o1" and k[1] in "xy":
        REPL2[k] = v
        REPL2[k + "_si"] = v + [("        RwUInt32 ioff;\n", "        RwInt32 ioff;\n")]
        REPL2[k + "_sj"] = v + [("        RwUInt32 joff;\n", "        RwInt32 joff;\n")]
        REPL2[k + "_sij"] = v + [("        RwUInt32 ioff;\n", "        RwInt32 ioff;\n"), ("        RwUInt32 joff;\n", "        RwInt32 joff;\n")]
REPL = REPL2
REPL = {}
for ik, iv in {"ch1": "ioff = i = 0", "ch2": "i = ioff = 0"}.items():
    for jk, jv in {"x": "j = 0, joff = 0", "w": "joff = 0, j = 0", "ch": "joff = j = 0", "ch2": "j = joff = 0"}.items():
        for nk, nv in NODES.items():
            for ok, ov in OUTS.items():
                REPL["%s%s%s%s" % (ik, jk, nk, ok)] = [(OLD, body(iv, jv, nv, ov))]
