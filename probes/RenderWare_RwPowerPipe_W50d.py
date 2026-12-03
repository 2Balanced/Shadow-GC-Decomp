"""Wave 50 (R1): fn_8049B350 with propagation on and the output walk counted by `i` (a test unit
shows a reused counter's zero copied into the strength-reduced offset: retail's mr r6,r8), the
index a copy of the difference held in `i` (a copy that propagation cannot remove)."""
SCORE = ["fn_8049B350"]
P = ("#pragma opt_propagation off\nRwDlPipelineNode *fn_8049B350(", "RwDlPipelineNode *fn_8049B350(")
IDX = "        diff = node - pipeline->nodes;\n        index = diff;\n        if (index < pipeline->numNodes - 1) {\n"
OUT = ("            for (k = 0; k < pipeline->numNodes - 1; k++) {\n                for (j = 0; j < pipeline->nodes[k].numOutputs; j++) {\n                    out = pipeline->nodes[k].outputs[j];\n                    if (out >= index) {\n                        if (index == out) {\n                            pipeline->nodes[k].outputs[j] = (RwUInt32)-1;\n                        } else {\n                            pipeline->nodes[k].outputs[j] = out - 1;\n                        }\n")
OUTI = OUT.replace("[k]", "[i]").replace("for (k = 0; k <", "for (i = 0; i <").replace("; k++)", "; i++)")
REPL = {}
idx = {
 "d": IDX,
 "i1": "        i = node - pipeline->nodes;\n        index = i;\n        if (index < pipeline->numNodes - 1) {\n",
 "i2": "        i = node - pipeline->nodes;\n        if (i < pipeline->numNodes - 1) {\n            index = i;\n",
 "i3": "        i = node - pipeline->nodes;\n        index = i;\n        if (i < pipeline->numNodes - 1) {\n",
 "d2": "        diff = node - pipeline->nodes;\n        if (diff < pipeline->numNodes - 1) {\n            index = diff;\n",
}
for pn, pp in (("on", [P]), ("off", [])):
    for o in ("k", "i"):
        for n, t in idx.items():
            r = list(pp) + [(IDX, t)]
            if o == "i":
                r.append((OUT, OUTI))
            REPL["%s_%s_%s" % (pn, o, n)] = r
