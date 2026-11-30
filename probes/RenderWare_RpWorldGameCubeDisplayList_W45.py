"""Wave 45 (w2): fn_8046D8C8's first six instructions."""
SCORE = ["fn_8046D8C8"]
OLD = "    *numStrips = 0;\n    *numVertices = 0;\n    run = 0;\n    for (i = 0; i < numIndices - 2; i++) {\n"
DECL = "    u32 run;\n    u32 i;\n"
F = "    for (i = 0; i < numIndices - 2; i++) {\n"
REPL = {
    "base": [],
    "forinit_ri": [(OLD, "    *numStrips = 0;\n    *numVertices = 0;\n    for (run = 0, i = 0; i < numIndices - 2; i++) {\n")],
    "forinit_ir": [(OLD, "    *numStrips = 0;\n    *numVertices = 0;\n    for (i = 0, run = 0; i < numIndices - 2; i++) {\n")],
    "idecl": [(DECL, "    u32 run;\n    u32 i = 0;\n"), (OLD, "    *numStrips = 0;\n    *numVertices = 0;\n    run = 0;\n    for (; i < numIndices - 2; i++) {\n")],
    "chain_run": [(OLD, "    *numStrips = *numVertices = run = 0;\n" + F)],
    "chain_run2": [(OLD, "    run = *numStrips = *numVertices = 0;\n" + F)],
    "chain_run3": [(OLD, "    *numVertices = *numStrips = run = 0;\n" + F)],
    "zero_u": [(OLD, "    *numStrips = 0U;\n    *numVertices = 0U;\n    run = 0;\n" + F)],
    "ptrs": [(DECL, "    u32 run;\n    u32 i;\n    s32 *a = numStrips;\n    s32 *b = numVertices;\n"), (OLD, "    *a = 0;\n    *b = 0;\n    run = 0;\n" + F)],
    "if_guard": [(OLD, "    *numStrips = 0;\n    *numVertices = 0;\n    run = 0;\n    i = 0;\n    if (i < numIndices - 2) do {\n"),
                 ("        indices++;\n    }\n    if (run", "        indices++;\n        i++;\n    } while (i < numIndices - 2);\n    if (run")],
    "i_last_store": [(OLD, "    *numStrips = 0;\n    run = 0;\n    i = 0;\n    *numVertices = 0;\n    for (; i < numIndices - 2; i++) {\n")],
    "i_first": [(OLD, "    i = 0;\n    *numStrips = 0;\n    *numVertices = 0;\n    run = 0;\n    for (; i < numIndices - 2; i++) {\n")],
}
