"""Wave 50 (R1): fn_8049B350: the output walk's offsets (retail: node offset a copy of the zeroed
counter, `mr r6,r8`; output offset `li r5,0`), written as variables of their own."""
SCORE = ["fn_8049B350"]
OLD = """            for (k = 0; k < pipeline->numNodes - 1; k++) {
                for (j = 0; j < pipeline->nodes[k].numOutputs; j++) {
                    out = pipeline->nodes[k].outputs[j];
                    if (out >= index) {
                        if (index == out) {
                            pipeline->nodes[k].outputs[j] = (RwUInt32)-1;
                        } else {
                            pipeline->nodes[k].outputs[j] = out - 1;
                        }
                    }
                }
            }
"""
NODE = "((RwDlPipelineNode *)((u8 *)pipeline->nodes + off))"
def body(outer_init, outer_step, inner_init, inner_step, outs, n=NODE):
    return ("            for (%s; k < pipeline->numNodes - 1; %s) {\n" % (outer_init, outer_step) +
            "                for (%s; j < %s->numOutputs; %s) {\n" % (inner_init, n, inner_step) +
            "                    out = %s;\n" % outs +
            "                    if (out >= index) {\n" +
            "                        if (index == out) {\n" +
            "                            %s = (RwUInt32)-1;\n" % outs +
            "                        } else {\n" +
            "                            %s = out - 1;\n" % outs +
            "                        }\n                    }\n                }\n            }\n")
DECL = "        RwUInt32 k;\n        RwUInt32 j;\n"
REPL = {}
outs_j = NODE + "->outputs[j]"
outs_o = "*(RwUInt32 *)((u8 *)%s->outputs + o)" % NODE
for dn, decl in (("a", "        RwUInt32 off;\n        RwUInt32 o;\n"), ("b", "        RwUInt32 o;\n        RwUInt32 off;\n")):
    for on, oi, os_ in (("copy", "k = 0, off = k", "k++, off += sizeof(RwDlPipelineNode)"),
                        ("copy2", "k = 0, off = k", "off += sizeof(RwDlPipelineNode), k++"),
                        ("zero", "k = 0, off = 0", "k++, off += sizeof(RwDlPipelineNode)"),
                        ("copyr", "off = 0, k = off", "k++, off += sizeof(RwDlPipelineNode)")):
        for inn, ii, is_, outs in (("j", "j = 0", "j++", outs_j),
                                   ("o", "j = 0, o = 0", "j++, o += sizeof(RwUInt32)", outs_o),
                                   ("o2", "j = 0, o = 0", "o += sizeof(RwUInt32), j++", outs_o),
                                   ("oc", "j = 0, o = j", "j++, o += sizeof(RwUInt32)", outs_o)):
            REPL["%s_%s_%s" % (dn, on, inn)] = [(DECL, DECL + decl), (OLD, body(oi, os_, ii, is_, outs))]
