"""Wave 44 (w5): fn_8049BA30: the outputs loop of the node block with the node offset as a variable
of its own (the lever that closed RxDependencyChase's fn_8049D934; retail: counter r26, offset r27)."""
SCORE = ["fn_8049BA30"]
OLD = """    RwInt32 i = src->numNodes - 1;
    RwUInt32 *outputs = block + i * 32;
    RwDlTopSortData *sort;
    for (; i >= 0; i--) {
        dst->nodes[i].outputs = outputs;
        if (src->nodes[i].outputs != NULL) {
            memcpy(dst->nodes[i].outputs, src->nodes[i].outputs, 32 * sizeof(RwUInt32));
        }
        outputs -= 32;
    }
"""
N = "((RwDlPipelineNode *)((u8 *)%s->nodes + offset))->outputs"
def v(decl, init, step, acc=N):
    d, s = acc % "dst", acc % "src"
    return [(OLD, decl + "    for (" + init + "; i >= 0; " + step + ") {\n        " + d + " = outputs;\n        if (" + s + " != NULL) {\n            memcpy(" + d + ", " + s + ", 32 * sizeof(RwUInt32));\n        }\n        outputs -= 32;\n    }\n")]
D1 = "    RwInt32 i = src->numNodes - 1;\n    RwInt32 offset;\n    RwUInt32 *outputs = block + i * 32;\n    RwDlTopSortData *sort;\n"
D2 = "    RwInt32 offset;\n    RwInt32 i = src->numNodes - 1;\n    RwUInt32 *outputs = block + i * 32;\n    RwDlTopSortData *sort;\n"
D3 = "    RwInt32 i = src->numNodes - 1;\n    RwUInt32 *outputs = block + i * 32;\n    RwInt32 offset;\n    RwDlTopSortData *sort;\n"
D4 = "    RwInt32 i = src->numNodes - 1;\n    RwUInt32 *outputs = block + i * 32;\n    RwDlTopSortData *sort;\n    RwInt32 offset;\n"
SZ = "(RwInt32)sizeof(RwDlPipelineNode)"
N2 = "(*(RwUInt32 **)((u8 *)%s->nodes + offset + 8))"
REPL = {}
for dk, d in (("1", D1), ("2", D2), ("3", D3), ("4", D4)):
    for sk, st in (("oi", "offset -= %s, i--" % SZ), ("io", "i--, offset -= %s" % SZ)):
        REPL["d%s_%s" % (dk, sk)] = v(d, "offset = i * %s" % SZ, st)
        REPL["d%s_%s_n2" % (dk, sk)] = v(d, "offset = i * %s" % SZ, st, N2)
