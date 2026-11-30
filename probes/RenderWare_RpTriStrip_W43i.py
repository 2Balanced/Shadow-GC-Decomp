r'''RenderWare/RpTriStrip.c (wave 43): fn_8045D3A8: the strip's saved register (retail r31).'''
H0 = '''u32 fn_8045D3A8(TriStripList *strip, TriStripEdge *edge, TriStripNode **buckets,
                RpBuildMeshTriangle *triangles, s32 trial) {
    u32 count = 0;
    TriStripEdge *alternate = NULL;
'''
REPL = {
    "knr": [(H0, '''u32 fn_8045D3A8(strip, edge, buckets, triangles, trial)
    TriStripList *strip;
    TriStripEdge *edge;
    TriStripNode **buckets;
    RpBuildMeshTriangle *triangles;
    s32 trial;
{
    u32 count = 0;
    TriStripEdge *alternate = NULL;
''')],
    "decl_top": [(H0, '''u32 fn_8045D3A8(TriStripList *strip, TriStripEdge *edge, TriStripNode **buckets,
                RpBuildMeshTriangle *triangles, s32 trial) {
    TriStripList *list;
    u32 count = 0;
    TriStripEdge *alternate = NULL;
    list = strip;
''')],
}
SCORE = ["fn_8045D3A8"]
