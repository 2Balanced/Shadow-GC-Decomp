r'''RenderWare/RpTriStrip.c (wave 43): fn_8045D898 (the strip generator): where the forward walk's
count is started, and the counter of the node free loop.'''
N0 = "                numUsed = saved + 1;\n                numUsed += fn_8045D3A8(forward, forwardEdge, buckets, triangles, trial);\n"
F0 = '''    for (i = 0; i < numTriangles; i++) {
        RwFreeListFree(freeLists[0], nodes[i]);
        nodes[i] = NULL;
    }
'''
REPL = {
    "n_copyinc": [(N0, "                numUsed = saved;\n                numUsed++;\n                numUsed += fn_8045D3A8(forward, forwardEdge, buckets, triangles, trial);\n")],
    "n_onefirst": [(N0, "                numUsed = 1 + saved;\n                numUsed += fn_8045D3A8(forward, forwardEdge, buckets, triangles, trial);\n")],
    "n_expr": [(N0, "                numUsed = saved + 1 + fn_8045D3A8(forward, forwardEdge, buckets, triangles, trial);\n")],
    "n_expr2": [(N0, "                numUsed = fn_8045D3A8(forward, forwardEdge, buckets, triangles, trial) + saved + 1;\n")],
    "n_expr3": [(N0, "                numUsed = (saved + 1) + fn_8045D3A8(forward, forwardEdge, buckets, triangles, trial);\n")],
    "f_j": [(F0, F0.replace("(i = 0; i < numTriangles; i++)", "(k = 0; k < numTriangles; k++)").replace("nodes[i]", "nodes[k]"))],
    "f_ptr": [(F0, '''    {
        TriStripNode **node = nodes;
        for (i = 0; i < numTriangles; i++) {
            RwFreeListFree(freeLists[0], *node);
            *node++ = NULL;
        }
    }
''')],
}
SCORE = ["fn_8045D898"]
REPL["both"] = REPL["n_copyinc"] + REPL["f_ptr"]
