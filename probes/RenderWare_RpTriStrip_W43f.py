r'''RenderWare/RpTriStrip.c (wave 43): fn_8045D3A8 (the strip walk): which saved register the strip takes.'''
H0 = '''u32 fn_8045D3A8(TriStripList *strip, TriStripEdge *edge, TriStripNode **buckets,
                RpBuildMeshTriangle *triangles, s32 trial) {
    u32 count = 0;
'''
REPL = {
    "void_local": [(H0, '''u32 fn_8045D3A8(void *list, TriStripEdge *edge, TriStripNode **buckets,
                RpBuildMeshTriangle *triangles, s32 trial) {
    TriStripList *strip = (TriStripList *)list;
    u32 count = 0;
''')],
    "same_local": [(H0, '''u32 fn_8045D3A8(TriStripList *list, TriStripEdge *edge, TriStripNode **buckets,
                RpBuildMeshTriangle *triangles, s32 trial) {
    TriStripList *strip = list;
    u32 count = 0;
''')],
    "const_local": [(H0, '''u32 fn_8045D3A8(TriStripList *list, TriStripEdge *edge, TriStripNode **buckets,
                RpBuildMeshTriangle *triangles, s32 trial) {
    TriStripList *const strip = list;
    u32 count = 0;
''')],
    "u32_param": [(H0, '''u32 fn_8045D3A8(u32 *list, TriStripEdge *edge, TriStripNode **buckets,
                RpBuildMeshTriangle *triangles, s32 trial) {
    TriStripList *strip = (TriStripList *)list;
    u32 count = 0;
''')],
}
SCORE = ["fn_8045D3A8"]
B0 = '''            dead = TRUE;
            blocked = dead;
'''
B1 = '''            blocked = dead = TRUE;
'''
U0 = '''                usable = FALSE;
                found = usable;
'''
U1 = '''                found = usable = FALSE;
'''
def rep_all(old, new):
    return (old, new)
REPL["chain"] = [(B0, B1), (B0, B1), (U0, U1), (U0, U1)]
REPL["noop"] = [("u32 fn_8045D3A8(", "u32 fn_8045D3A8(")]
