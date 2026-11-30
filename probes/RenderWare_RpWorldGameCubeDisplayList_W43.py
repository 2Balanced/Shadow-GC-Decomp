"""Wave 43: fn_8046D8C8's first six instructions (retail: zero r9, store, run r8, store, counter
r9): statement orders of the three initialisations and the counter's declaration."""
import itertools

SCORE = ["fn_8046D8C8"]
OLD = "    *numStrips = 0;\n    *numVertices = 0;\n    run = 0;\n    for (i = 0; i < numIndices - 2; i++) {\n"
DECL = "    u32 run;\n    u32 i;\n"
S = {"s": "    *numStrips = 0;\n", "v": "    *numVertices = 0;\n", "r": "    run = 0;\n"}
REPL = {"base": []}
for o in itertools.permutations("svr"):
    o = "".join(o)
    REPL["o_" + o] = [(OLD, "".join(S[k] for k in o) + "    for (i = 0; i < numIndices - 2; i++) {\n")]
    REPL["d_" + o] = [(DECL, "    u32 i;\n    u32 run;\n"),
                      (OLD, "".join(S[k] for k in o) + "    for (i = 0; i < numIndices - 2; i++) {\n")]
REPL["init_decl"] = [(DECL, "    u32 run = 0;\n    u32 i;\n"), (OLD, "    *numStrips = 0;\n    *numVertices = 0;\n    for (i = 0; i < numIndices - 2; i++) {\n")]
REPL["init_decl2"] = [(DECL, "    u32 i;\n    u32 run = 0;\n"), (OLD, "    *numStrips = 0;\n    *numVertices = 0;\n    for (i = 0; i < numIndices - 2; i++) {\n")]
REPL["chain"] = [(OLD, "    *numStrips = *numVertices = 0;\n    run = 0;\n    for (i = 0; i < numIndices - 2; i++) {\n")]
REPL["chain2"] = [(OLD, "    *numVertices = *numStrips = 0;\n    run = 0;\n    for (i = 0; i < numIndices - 2; i++) {\n")]
