"""Wave 51 (R3): fn_8046D8C8's prologue: the zero stored to both counts in r9 (retail) for r10."""
SCORE = ["fn_8046D8C8"]
P = "    u32 run;\n    u32 i;\n\n    *numStrips = 0;\n    *numVertices = 0;\n    run = 0;\n    for (i = 0; i < numIndices - 2; i++) {\n"
V = {
 "chain": "    u32 run;\n    u32 i;\n\n    *numStrips = *numVertices = 0;\n    run = 0;\n    for (i = 0; i < numIndices - 2; i++) {\n",
 "iz": "    u32 run;\n    u32 i;\n\n    i = 0;\n    *numStrips = i;\n    *numVertices = i;\n    run = 0;\n    for (; i < numIndices - 2; i++) {\n",
 "ord": "    u32 i;\n    u32 run;\n\n    *numStrips = 0;\n    *numVertices = 0;\n    run = 0;\n    for (i = 0; i < numIndices - 2; i++) {\n",
 "runz": "    u32 run;\n    u32 i;\n\n    run = 0;\n    *numStrips = 0;\n    *numVertices = 0;\n    for (i = 0; i < numIndices - 2; i++) {\n",
 "runz2": "    u32 run;\n    u32 i;\n\n    *numStrips = 0;\n    run = 0;\n    *numVertices = 0;\n    for (i = 0; i < numIndices - 2; i++) {\n",
 "s32z": "    u32 run;\n    u32 i;\n\n    *numStrips = (s32)0;\n    *numVertices = 0;\n    run = 0;\n    for (i = 0; i < numIndices - 2; i++) {\n",
 "zv": "    u32 run;\n    u32 i;\n    s32 zero = 0;\n\n    *numStrips = zero;\n    *numVertices = zero;\n    run = 0;\n    for (i = 0; i < numIndices - 2; i++) {\n",
 "zv2": "    s32 zero = 0;\n    u32 run;\n    u32 i;\n\n    *numStrips = zero;\n    *numVertices = zero;\n    run = 0;\n    for (i = 0; i < numIndices - 2; i++) {\n",
 "zv3": "    u32 run;\n    s32 zero = 0;\n    u32 i;\n\n    *numStrips = zero;\n    *numVertices = zero;\n    run = 0;\n    for (i = 0; i < numIndices - 2; i++) {\n",
 "rz": "    u32 run;\n    u32 i;\n\n    run = 0;\n    *numStrips = run;\n    *numVertices = run;\n    for (i = 0; i < numIndices - 2; i++) {\n",
}
REPL = {"base": []}
for k, v in V.items():
    REPL[k] = [(P, v)]
