"""Wave 49 (r1): fn_8049B350's output walk: a counter of its own declared next to j."""
SCORE = ["fn_8049B350"]
L = """            for (i = 0, ioff = i; i < pipeline->numNodes - 1; ioff += sizeof(RwDlPipelineNode), i++) {
                for (j = 0, joff = 0; j < ((RwDlPipelineNode *)(ioff + (RwUInt32)pipeline->nodes))->numOutputs; joff += sizeof(RwUInt32), j++) {
                    out = *(RwUInt32 *)((RwUInt8 *)((RwDlPipelineNode *)(ioff + (RwUInt32)pipeline->nodes))->outputs + joff);
                    if (out >= index) {
                        if (index == out) {
                            *(RwUInt32 *)((RwUInt8 *)((RwDlPipelineNode *)(ioff + (RwUInt32)pipeline->nodes))->outputs + joff) = (RwUInt32)-1;
                        } else {
                            *(RwUInt32 *)((RwUInt8 *)((RwDlPipelineNode *)(ioff + (RwUInt32)pipeline->nodes))->outputs + joff) = out - 1;
                        }
                    }
                }
            }
"""
K = L.replace("i = 0, ioff = i; i <", "k = 0, ioff = k; k <").replace("), i++)", "), k++)")
K2 = K.replace("j = 0, joff = 0;", "j = 0;").replace("joff += sizeof(RwUInt32), j++", "j++").replace(
    "*(RwUInt32 *)((RwUInt8 *)((RwDlPipelineNode *)(ioff + (RwUInt32)pipeline->nodes))->outputs + joff)",
    "((RwDlPipelineNode *)(ioff + (RwUInt32)pipeline->nodes))->outputs[j]")
J = "        RwUInt32 j;\n\n        if (node->initializationData"
REPL = {}
for pos, anchor in {"bj": "        RwUInt32 j;\n", "aj": "        RwUInt32 j;\n"}.items():
    dec = "        RwUInt32 k;\n        RwUInt32 j;\n" if pos == "bj" else "        RwUInt32 j;\n        RwUInt32 k;\n"
    REPL["k_" + pos] = [(L, K), (J, J.replace("        RwUInt32 j;\n", dec))]
    REPL["k2_" + pos] = [(L, K2), (J, J.replace("        RwUInt32 j;\n", dec))]
K3 = """            for (k = 0; k < pipeline->numNodes - 1; k++) {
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
dec = "        RwUInt32 k;\n        RwUInt32 j;\n"
PON = [("#pragma opt_propagation off\nRwDlPipelineNode *fn_8049B350(", "RwDlPipelineNode *fn_8049B350("),
       ("    return node;\n}\n#pragma opt_propagation reset\n", "    return node;\n}\n")]
REPL = {"k2_bj": REPL["k2_bj"],
        "k3": [(L, K3), (J, J.replace("        RwUInt32 j;\n", dec))],
        "k3_on": [(L, K3), (J, J.replace("        RwUInt32 j;\n", dec))] + PON,
        "k2_on": REPL["k2_bj"] + PON}
R2 = {}
for base in ["k3", "k3_on"]:
    for tk, tv in {"sk": "        RwInt32 k;\n", "u16": "        RwUInt16 k;\n", "u8": "        RwUInt8 k;\n", "s16": "        RwInt16 k;\n"}.items():
        r = [(a, b.replace("        RwUInt32 k;\n", tv)) for a, b in REPL[base]]
        R2[base + "_" + tk] = r
REPL = R2
