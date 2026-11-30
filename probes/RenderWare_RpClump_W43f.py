r'''RenderWare/RpClump.c (wave 43): RpClumpDestroy's walks: callbacks with a data argument (as
RenderWare's callbacks have) and for-loop forms; scored on the function and RpClumpStreamRead.'''
import os
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "RenderWare", "RpClump.c"), encoding="utf-8").read()
A = _src.index("static inline u32 *ClumpDestroyAtomicCB(u32 *atomic) {")
B = _src.index("typedef struct ClumpLLLink {")
OLD = _src[A:B]
V1 = OLD.replace("ClumpDestroyAtomicCB(u32 *atomic) {", "ClumpDestroyAtomicCB(u32 *atomic, void *data) {") \
        .replace("ClumpDestroyLightCB(u32 *light) {", "ClumpDestroyLightCB(u32 *light, void *data) {") \
        .replace("ClumpDestroyCameraCB(u32 *camera) {", "ClumpDestroyCameraCB(u32 *camera, void *data) {") \
        .replace("CB(object) == NULL", "CB(object, NULL) == NULL")
V2 = OLD.replace('''        cur = (u32 *)node[2];
        end = node + 2;
        while (cur != end) {
            object = cur - 0x10;
            cur = (u32 *)cur[0];
            if (ClumpDestroyAtomicCB(object) == NULL) {
                break;
            }
        }''', '''        end = node + 2;
        for (cur = (u32 *)node[2]; cur != end;) {
            object = cur - 0x10;
            cur = (u32 *)cur[0];
            if (ClumpDestroyAtomicCB(object) == NULL) {
                break;
            }
        }''')
REPL = {"data_arg": [(OLD, V1)], "for_atomic": [(OLD, V2)]}
SCORE = ["fn_80457468", "fn_80457698"]
