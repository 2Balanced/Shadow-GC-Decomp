"""Wave 53 (R5): fn_8046DA24 - retail's unrolled copies keep one pointer per copy (a chain of adds): scoped pragmas."""
SCORE = ["fn_8046DA24"]
src = open("src/RenderWare/RpWorldGameCubeDisplayList.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
A = "u32 indexType, s32 swap, u8 *out) {"
REPL = {}
for pr, val in (("opt_lifetimes", "on"), ("opt_lifetimes", "off"), ("opt_propagation", "off"), ("opt_common_subs", "off"),
                ("opt_loop_invariants", "off"), ("opt_strength_reduction", "off"), ("opt_dead_assignments", "off"),
                ("opt_unroll_loops", "off"), ("opt_strength_reduction_strict", "on"), ("opt_pointer_analysis", "on"),
                ("opt_vectorize_loops", "on"), ("ppc_unroll_speculative", "off")):
    a = src.rindex("void fn_8046DA24(", 0, src.index(A))
    b = src.index("\n}\n", a) + 3
    REPL["%s_%s" % (pr, val)] = [(src, src[:a] + "#pragma %s %s\n" % (pr, val) + src[a:b] + "#pragma %s reset\n" % pr + src[b:])]
