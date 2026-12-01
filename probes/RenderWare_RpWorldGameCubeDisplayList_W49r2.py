"""Wave 49 (r2): fn_8046D8C8's zero stores through r9 ahead of the counter's li r9,0."""
SCORE = ["fn_8046D8C8"]
OLD = "    *numStrips = 0;\n    *numVertices = 0;\n    run = 0;\n    for (i = 0; i < numIndices - 2; i++) {\n"
DECL = "    u32 run;\n    u32 i;\n"
SIG = "void fn_8046D8C8(u16 *indices, u32 numIndices, s32 *numStrips, s32 *numVertices, s32 swap) {"
END = "        indices++;\n    }\n    if (run != 0) {\n        CLOSE_STRIP();\n    }\n}\n"
V = {
 "chain": "    *numStrips = *numVertices = 0;\n    run = 0;\n    for (i = 0; i < numIndices - 2; i++) {\n",
 "chain2": "    *numVertices = *numStrips = 0;\n    run = 0;\n    for (i = 0; i < numIndices - 2; i++) {\n",
 "runfirst": "    run = 0;\n    *numStrips = 0;\n    *numVertices = 0;\n    for (i = 0; i < numIndices - 2; i++) {\n",
 "runchain": "    *numStrips = 0;\n    *numVertices = 0;\n    for (run = 0, i = 0; i < numIndices - 2; i++) {\n",
 "irun": "    *numStrips = 0;\n    *numVertices = 0;\n    for (i = 0, run = 0; i < numIndices - 2; i++) {\n",
 "allchain": "    *numStrips = *numVertices = run = 0;\n    for (i = 0; i < numIndices - 2; i++) {\n",
}
REPL = {}
for n, v in V.items():
    for dn, d in {"ri": DECL, "ir": "    u32 i;\n    u32 run;\n"}.items():
        for pr in ("", "opt_propagation", "opt_dead_assignments", "opt_lifetimes", "opt_common_subs"):
            r = [(OLD, v), (DECL, d)]
            if pr:
                r += [(SIG, "#pragma %s off\n" % pr + SIG), (END, END + "#pragma %s reset\n" % pr)]
            REPL["%s_%s_%s" % (n, dn, pr or "x")] = r
