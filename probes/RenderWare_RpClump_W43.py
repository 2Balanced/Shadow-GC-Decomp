r'''RenderWare/RpClump.c (wave 43): RpClumpDestroy (fn_80457468) and its eight copies in
RpClumpStreamRead (fn_80457698): declaration orders of the member loops.'''
import itertools
L0 = '''static inline void ClumpDestroyLights(u32 *node) {
    u32 *end = node + 4;
    u32 *cur = (u32 *)node[4];
    u32 *light;
'''
C0 = '''static inline void ClumpDestroyCameras(u32 *node) {
    u32 *end = node + 6;
    u32 *cur = (u32 *)node[6];
    u32 *camera;
'''
def lv(order, name, off, fn):
    d = {"e": "    u32 *end;\n", "c": "    u32 *cur;\n", "x": "    u32 *%s;\n" % name}
    return ("static inline void %s(u32 *node) {\n" % fn) + "".join(d[k] for k in order) + \
        "    end = node + %d;\n    cur = (u32 *)node[%d];\n" % (off, off)
REPL = {}
for order in itertools.permutations("ecx"):
    o = "".join(order)
    REPL["lc_" + o] = [(L0, lv(o, "light", 4, "ClumpDestroyLights")), (C0, lv(o, "camera", 6, "ClumpDestroyCameras"))]
SCORE = ["fn_80457468", "fn_80457698"]
