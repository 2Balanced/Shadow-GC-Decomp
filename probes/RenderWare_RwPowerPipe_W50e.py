"""Wave 50 (R1): fn_8049B350 with propagation on: the node's index computed into the walk's
counter `k` (reused by the walk: its zero is copied into the offset, mr r6,r8) and copied to
`index` (live across the walk, so the copy stays: mr r31,r6)."""
SCORE = ["fn_8049B350"]
P = ("#pragma opt_propagation off\nRwDlPipelineNode *fn_8049B350(", "RwDlPipelineNode *fn_8049B350(")
IDX = "        diff = node - pipeline->nodes;\n        index = diff;\n        if (index < pipeline->numNodes - 1) {\n"
REPL = {
 "k1": [P, (IDX, "        k = node - pipeline->nodes;\n        index = k;\n        if (index < pipeline->numNodes - 1) {\n")],
 "k2": [P, (IDX, "        k = node - pipeline->nodes;\n        index = k;\n        if (k < pipeline->numNodes - 1) {\n")],
 "k3": [P, (IDX, "        k = diff = node - pipeline->nodes;\n        index = k;\n        if (index < pipeline->numNodes - 1) {\n")],
 "j1": [P, (IDX, "        j = node - pipeline->nodes;\n        index = j;\n        if (index < pipeline->numNodes - 1) {\n")],
 "o1": [P, (IDX, "        out = node - pipeline->nodes;\n        index = out;\n        if (index < pipeline->numNodes - 1) {\n")],
}
