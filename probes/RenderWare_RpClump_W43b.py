r'''RenderWare/RpClump.c (wave 43): RpClumpDestroy (fn_80457468) written as the clump's member walks
(RpClumpForAllAtomics/Lights/Cameras with destroy callbacks, all expanded), scored on the function and
on its eight copies in RpClumpStreamRead (fn_80457698).'''
import os
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "RenderWare", "RpClump.c")).read()
A = _src.find("static inline void ClumpDestroyLights(u32 *node) {")
if A < 0:  # the walks this table settled on (variant d_ceo) are in the source since wave 43
    A = _src.index("static inline u32 *ClumpDestroyAtomicCB(u32 *atomic) {")
B = _src.index("typedef struct ClumpLLLink {")
OLD = _src[A:B]
TAIL = '''    if (node[1] != 0) {
        fn_80487208(node[1]);
    }
    { u8 *manager = *(u8 **)(lbl_805F15B4 + clumpModule.globalsOffset + 4);
    ((void (*)(u8 *, u32 *))*(u32 *)(lbl_805F15B4 + 0x11C))(manager, node);
    return 1;
 } }
'''
CB = '''static inline u32 *ClumpDestroyAtomicCB(u32 *atomic) {
    fn_80456FD8((u8 *)atomic);
    return atomic;
}

static inline u32 *ClumpDestroyLightCB(u32 *light) {
    fn_80457630(*(u8 **)((u8 *)light + clumpLightExtOffset), (u8 *)light);
    fn_8045ACD4(light);
    return light;
}

static inline u32 *ClumpDestroyCameraCB(u32 *camera) {
    fn_80457664(*(u8 **)((u8 *)camera + clumpCameraExtOffset), (u8 *)camera);
    fn_804859F8(camera);
    return camera;
}
'''
def walk(var, first, term, obj, cb, decl):
    d = {"c": "        u32 *cur;\n", "e": "        u32 *end;\n", "n": "        u32 *next;\n", "o": "        u32 *object;\n"}
    s = "    {\n" + "".join(d[k] for k in decl)
    s += "        cur = %s;\n        end = %s;\n        while (cur != end) {\n" % (first, term)
    s += "            object = %s;\n            next = (u32 *)cur[0];\n" % obj
    s += "            if (%s(object) == NULL) {\n                break;\n            }\n            cur = next;\n        }\n    }\n" % cb
    return s
def body(decl):
    s = CB + "\ninline u32 fn_80457468(u32 *node) {\n    fn_80482144(lbl_8056D7F8, node);\n"
    s += walk("a", "(u32 *)node[2]", "node + 2", "cur - 0x10", "ClumpDestroyAtomicCB", decl)
    s += walk("l", "(u32 *)node[4]", "node + 4", "(u32 *)((u8 *)(cur - 1) - clumpLightExtOffset)", "ClumpDestroyLightCB", decl)
    s += walk("c", "(u32 *)node[6]", "node + 6", "(u32 *)((u8 *)(cur - 1) - clumpCameraExtOffset)", "ClumpDestroyCameraCB", decl)
    s += "    {\n" + TAIL + "}\n\n"
    return s
REPL = {}
import itertools
for decl in itertools.permutations("ceno"):
    REPL["w_" + "".join(decl)] = [(OLD, body("".join(decl)))]
SCORE = ["fn_80457468", "fn_80457698"]
def walk2(first, term, obj, cb, decl):
    d = {"c": "        u32 *cur;\n", "e": "        u32 *end;\n", "o": "        u32 *object;\n"}
    s = "    {\n" + "".join(d[k] for k in decl)
    s += "        cur = %s;\n        end = %s;\n        while (cur != end) {\n" % (first, term)
    s += "            object = %s;\n            cur = (u32 *)cur[0];\n" % obj
    s += "            if (%s(object) == NULL) {\n                break;\n            }\n        }\n    }\n" % cb
    return s
def body2(decl):
    s = CB + "\ninline u32 fn_80457468(u32 *node) {\n    fn_80482144(lbl_8056D7F8, node);\n"
    s += walk2("(u32 *)node[2]", "node + 2", "cur - 0x10", "ClumpDestroyAtomicCB", decl)
    s += walk2("(u32 *)node[4]", "node + 4", "(u32 *)((u8 *)(cur - 1) - clumpLightExtOffset)", "ClumpDestroyLightCB", decl)
    s += walk2("(u32 *)node[6]", "node + 6", "(u32 *)((u8 *)(cur - 1) - clumpCameraExtOffset)", "ClumpDestroyCameraCB", decl)
    s += "    {\n" + TAIL + "}\n\n"
    return s
for decl in itertools.permutations("ceo"):
    REPL["d_" + "".join(decl)] = [(OLD, body2("".join(decl)))]
def body3(da, dl):
    s = CB + "\ninline u32 fn_80457468(u32 *node) {\n    fn_80482144(lbl_8056D7F8, node);\n"
    s += walk2("(u32 *)node[2]", "node + 2", "cur - 0x10", "ClumpDestroyAtomicCB", da)
    s += walk2("(u32 *)node[4]", "node + 4", "(u32 *)((u8 *)(cur - 1) - clumpLightExtOffset)", "ClumpDestroyLightCB", dl)
    s += walk2("(u32 *)node[6]", "node + 6", "(u32 *)((u8 *)(cur - 1) - clumpCameraExtOffset)", "ClumpDestroyCameraCB", dl)
    s += "    {\n" + TAIL + "}\n\n"
    return s
for da in itertools.permutations("ceo"):
    for dl in itertools.permutations("ceo"):
        REPL["p_%s_%s" % ("".join(da), "".join(dl))] = [(OLD, body3("".join(da), "".join(dl)))]
PRAGMAS = {
    "life": ("#pragma opt_lifetimes off\n", "#pragma opt_lifetimes reset\n"),
    "cse": ("#pragma opt_common_subs off\n", "#pragma opt_common_subs reset\n"),
    "licm": ("#pragma opt_loop_invariants off\n", "#pragma opt_loop_invariants reset\n"),
    "pa": ("#pragma opt_pointer_analysis on\n", "#pragma opt_pointer_analysis reset\n"),
    "prop": ("#pragma opt_propagation off\n", "#pragma opt_propagation reset\n"),
    "life_cse": ("#pragma opt_lifetimes off\n#pragma opt_common_subs off\n", "#pragma opt_common_subs reset\n#pragma opt_lifetimes reset\n"),
}
def body4(da, dl, pre, post):
    s = body3(da, dl)
    i = s.index("inline u32 fn_80457468(u32 *node) {")
    return s[:i] + pre + s[i:] + post
for pn, (pre, post) in PRAGMAS.items():
    for da in ("ceo", "oec"):
        for dl in ("ceo", "oec"):
            REPL["g_%s_%s_%s" % (pn, da, dl)] = [(OLD, body4(da, dl, pre, post))]
def body5(da, dl, wrap_inline):
    s = body3(da, dl)
    s = s.replace("inline u32 fn_80457468(u32 *node) {", "static inline u32 ClumpDestroy(u32 *node) {")
    s += ("inline " if wrap_inline else "") + "u32 fn_80457468(u32 *node) {\n    return ClumpDestroy(node);\n}\n\n"
    return s
for da in ("ceo", "oec", "eco", "coe"):
    for dl in ("ceo", "oec"):
        REPL["x_%s_%s" % (da, dl)] = [(OLD, body5(da, dl, True))]
