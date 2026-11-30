"""Wave 46 (r1): fn_8046D8C8, the stores' zero (retail r9, shared with the counter set after)."""
SCORE = ["fn_8046D8C8"]
H = """    *numStrips = 0;
    *numVertices = 0;
    run = 0;
    for (i = 0; i < numIndices - 2; i++) {"""
V = {
 "chain": "    *numStrips = *numVertices = 0;\n    run = 0;\n    for (i = 0; i < numIndices - 2; i++) {",
 "chain2": "    *numVertices = *numStrips = 0;\n    run = 0;\n    for (i = 0; i < numIndices - 2; i++) {",
 "chain3": "    *numStrips = *numVertices = run = 0;\n    for (i = 0; i < numIndices - 2; i++) {",
 "i_while": "    *numStrips = 0;\n    *numVertices = 0;\n    run = 0;\n    i = 0;\n    for (; i < numIndices - 2; i++) {",
 "limit": "    u32 limit;\n    *numStrips = 0;\n    *numVertices = 0;\n    run = 0;\n    limit = numIndices - 2;\n    for (i = 0; i < limit; i++) {",
 "zero": "    s32 zero = 0;\n    *numStrips = zero;\n    *numVertices = zero;\n    run = 0;\n    for (i = 0; i < numIndices - 2; i++) {",
 "runfirst": "    run = 0;\n    *numStrips = 0;\n    *numVertices = 0;\n    for (i = 0; i < numIndices - 2; i++) {",
 "count_dn": "    *numStrips = 0;\n    *numVertices = 0;\n    run = 0;\n    for (i = 0; i < numIndices - 2; i++) {",
}
REPL = {k: [(H, v)] for k, v in V.items()}
REPL["ptr_i"] = [(H, "    *numStrips = 0;\n    *numVertices = 0;\n    for (run = 0, i = 0; i < numIndices - 2; i++) {")]
