r'''RenderWare/RpTriStrip.c (wave 43): fn_8045D3A8 (the strip walk): which saved register the strip takes.'''
H0 = '''u32 fn_8045D3A8(TriStripList *strip, TriStripEdge *edge, TriStripNode **buckets,
                RpBuildMeshTriangle *triangles, s32 trial) {
    u32 count = 0;
'''
def hdr(param, local):
    return '''u32 fn_8045D3A8(%s, TriStripEdge *edge, TriStripNode **buckets,
                RpBuildMeshTriangle *triangles, s32 trial) {
%s    u32 count = 0;
''' % (param, local)
REPL = {
    "noop": [(H0, H0)],
    "const_local": [(H0, hdr("TriStripList *list", "    TriStripList *const strip = list;\n"))],
    "void_const": [(H0, hdr("void *list", "    TriStripList *const strip = (TriStripList *)list;\n"))],
    "register": [(H0, hdr("register TriStripList *strip", ""))],
    "const_param": [(H0, hdr("TriStripList *const strip", ""))],
}
SCORE = ["fn_8045D3A8"]
C0 = "        edge = TriStripNodeEdge(node, strip->indices[strip->numIndices - 1], vertex);\n"
LAST = "strip->indices[strip->numIndices - 1]"
def m(i):
    e = "node->edges[%d]" % i
    return "((%s->vertIndex[0] == %s && %s->vertIndex[1] == vertex) || (%s->vertIndex[0] == vertex && %s->vertIndex[1] == %s))" % (e, LAST, e, e, e, LAST)
TERN = "        edge = %s ? node->edges[0] : %s ? node->edges[1] : %s ? node->edges[2] : NULL;\n" % (m(0), m(1), m(2))
IFS = ("        if %s {\n            edge = node->edges[0];\n        } else if %s {\n            edge = node->edges[1];\n"
       "        } else if %s {\n            edge = node->edges[2];\n        } else {\n            edge = NULL;\n        }\n") % (m(0), m(1), m(2))
FN0 = '''static inline TriStripEdge *TriStripNodeEdge(TriStripNode *node, u16 first, u16 second) {
    if ((node->edges[0]->vertIndex[0] == first && node->edges[0]->vertIndex[1] == second) ||
        (node->edges[0]->vertIndex[0] == second && node->edges[0]->vertIndex[1] == first)) {
        return node->edges[0];
    }
    if ((node->edges[1]->vertIndex[0] == first && node->edges[1]->vertIndex[1] == second) ||
        (node->edges[1]->vertIndex[0] == second && node->edges[1]->vertIndex[1] == first)) {
        return node->edges[1];
    }
    if ((node->edges[2]->vertIndex[0] == first && node->edges[2]->vertIndex[1] == second) ||
        (node->edges[2]->vertIndex[0] == second && node->edges[2]->vertIndex[1] == first)) {
        return node->edges[2];
    }
    return NULL;
}'''
FN1 = FN0.replace("TriStripNode *node, u16 first, u16 second", "TriStripNode *node, TriStripList *strip, u16 second").replace("first", "strip->indices[strip->numIndices - 1]")
C1 = "        edge = TriStripNodeEdge(node, strip, vertex);\n"
REPL["tern"] = [(C0, TERN)]
REPL["ifs"] = [(C0, IFS)]
REPL["fn_strip"] = [(FN0, FN1), (C0, C1)]
