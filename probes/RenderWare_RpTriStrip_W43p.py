r'''RenderWare/RpTriStrip.c (wave 43): optimizer pragmas around one function at a time.'''
# the pragma pairs tried around each function, one function at a time
import os
PRAGMAS = {
    "life": ("#pragma opt_lifetimes off\n", "#pragma opt_lifetimes reset\n"),
    "cse": ("#pragma opt_common_subs off\n", "#pragma opt_common_subs reset\n"),
    "licm": ("#pragma opt_loop_invariants off\n", "#pragma opt_loop_invariants reset\n"),
    "pa": ("#pragma opt_pointer_analysis on\n", "#pragma opt_pointer_analysis reset\n"),
    "prop": ("#pragma opt_propagation off\n", "#pragma opt_propagation reset\n"),
    "dead": ("#pragma opt_dead_assignments off\n", "#pragma opt_dead_assignments reset\n"),
    "sr": ("#pragma opt_strength_reduction off\n", "#pragma opt_strength_reduction reset\n"),
    "unroll": ("#pragma opt_unroll_loops off\n", "#pragma opt_unroll_loops reset\n"),
    "sched": ("#pragma scheduling off\n", "#pragma scheduling reset\n"),
    "peep": ("#pragma peephole off\n", "#pragma peephole reset\n"),
    "life_cse": ("#pragma opt_lifetimes off\n#pragma opt_common_subs off\n", "#pragma opt_common_subs reset\n#pragma opt_lifetimes reset\n"),
}
def make(unit, funcs):
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", unit + ".c")
    src = open(path, encoding="utf-8").read()
    repl = {}
    for sym, anchor in funcs.items():
        a = src.index(anchor)
        # the function ends at the first line that is exactly "}" after the anchor
        b = src.index("\n}\n", a) + 3
        body = src[a:b]
        for name, (pre, post) in PRAGMAS.items():
            repl["%s_%s" % (sym[-6:], name)] = [(body, pre + body + post)]
    return repl

FUNCS = {
    "fn_8045CA38": "s32 fn_8045CA38(u32 **left_argument, u32 **right_argument) {",
    "fn_8045D3A8": "u32 fn_8045D3A8(TriStripList *strip, TriStripEdge *edge, TriStripNode **buckets,",
    "fn_8045E904": "RpMeshHeader *fn_8045E904(RpBuildMesh *buildMesh, s32 mode, s32 keepWinding) {",
    "fn_8045EF64": "u32 *fn_8045EF64(u32 *object, u32 data) {",
}
REPL = make("RenderWare/RpTriStrip", FUNCS)
SCORE = list(FUNCS)
