"""Wave 45 (w1), RpClump: RpClumpDestroy's three member walks as inline functions of their own, so
that their variables are an expansion's locals both in the stand-alone fn_80457468 and in the
reader's copies (fn_80457698)."""
import itertools
SCORE = ["fn_80457468", "fn_80457698"]
WALKS = [("2", "object = cur - 0x10;", "ClumpDestroyAtomicCB", "ClumpWalkAtomics"),
         ("4", "object = (u32 *)((u8 *)(cur - 1) - clumpLightExtOffset);", "ClumpDestroyLightCB", "ClumpWalkLights"),
         ("6", "object = (u32 *)((u8 *)(cur - 1) - clumpCameraExtOffset);", "ClumpDestroyCameraCB", "ClumpWalkCameras")]
def block(n, obj, cb):
    return """    {
        u32 *cur;
        u32 *end;
        u32 *object;
        cur = (u32 *)node[%s];
        end = node + %s;
        while (cur != end) {
            %s
            cur = (u32 *)cur[0];
            if (%s(object) == NULL) {
                break;
            }
        }
    }
""" % (n, n, obj, cb)
def helper(n, obj, cb, name, order, init):
    d = "".join("    u32 *%s;\n" % v for v in order)
    if init == "a":
        ini = "    cur = (u32 *)node[%s];\n    end = node + %s;\n" % (n, n)
    else:
        ini = "    end = node + %s;\n    cur = (u32 *)node[%s];\n" % (n, n)
    return """static inline void %s(u32 *node) {
%s%s    while (cur != end) {
        %s
        cur = (u32 *)cur[0];
        if (%s(object) == NULL) {
            break;
        }
    }
}

""" % (name, d, ini, obj, cb)
ANCH = "inline u32 fn_80457468(u32 *node) {"
REPL = {}
for order in itertools.permutations(["cur", "end", "object"]):
    for init in "ab":
        r = []
        hs = ""
        for n, obj, cb, name in WALKS:
            hs += helper(n, obj, cb, name, order, init)
            r.append((block(n, obj, cb), "    %s(node);\n" % name))
        r.insert(0, (ANCH, hs + ANCH))
        REPL["w_" + "".join(o[0] for o in order) + init] = r
