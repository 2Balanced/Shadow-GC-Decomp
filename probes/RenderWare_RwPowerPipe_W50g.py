"""Wave 50 (R1): fn_8049B350 with propagation on: the index assigned inside the test (the
assignment's value a temporary of its own, copied to index: retail's add r6 / mr r31,r6), the
output walk counted by a reused counter (its zero copied into the offset: mr r6,r8)."""
SCORE = ["fn_8049B350"]
P = ("#pragma opt_propagation off\nRwDlPipelineNode *fn_8049B350(", "RwDlPipelineNode *fn_8049B350(")
IDX = "        diff = node - pipeline->nodes;\n        index = diff;\n        if (index < pipeline->numNodes - 1) {\n"
OUT = ("            for (k = 0; k < pipeline->numNodes - 1; k++) {\n                for (j = 0; j < pipeline->nodes[k].numOutputs; j++) {\n                    out = pipeline->nodes[k].outputs[j];\n                    if (out >= index) {\n                        if (index == out) {\n                            pipeline->nodes[k].outputs[j] = (RwUInt32)-1;\n                        } else {\n                            pipeline->nodes[k].outputs[j] = out - 1;\n                        }\n")
def walk(w): return OUT.replace("[k]", "[%s]" % w).replace("for (k = 0; k <", "for (%s = 0; %s <" % (w, w)).replace("; k++)", "; %s++)" % w)
ids = {
 "a": "        if ((index = node - pipeline->nodes) < pipeline->numNodes - 1) {\n",
 "b": "        if ((index = diff = node - pipeline->nodes) < pipeline->numNodes - 1) {\n",
 "c": "        if ((RwUInt32)(diff = node - pipeline->nodes) < pipeline->numNodes - 1) {\n            index = diff;\n",
 "d": "        diff = node - pipeline->nodes;\n        if ((index = diff) < pipeline->numNodes - 1) {\n",
}
REPL = {}
for n, t in ids.items():
    for w in ("k", "i", "j", "out"):
        r = [P, (IDX, t)]
        if w != "k":
            r.append((OUT, walk(w)))
        REPL["%s_%s" % (n, w)] = r
ids2 = {
 "e": "        diff = node - pipeline->nodes;\n        index = diff;\n        if ((RwUInt32)diff < pipeline->numNodes - 1) {\n",
 "f": "        index = diff = node - pipeline->nodes;\n        if ((RwUInt32)diff < pipeline->numNodes - 1) {\n",
 "g": "        index = diff = node - pipeline->nodes;\n        if (index < pipeline->numNodes - 1) {\n",
 "h": "        diff = node - pipeline->nodes;\n        index = diff;\n        if (diff < (RwInt32)(pipeline->numNodes - 1)) {\n",
}
for n, t in ids2.items():
    for w in ("k", "i"):
        r = [P, (IDX, t)]
        if w != "k":
            r.append((OUT, walk(w)))
        REPL["%s_%s" % (n, w)] = r
