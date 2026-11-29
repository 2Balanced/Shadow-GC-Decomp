"""Wave 42, RenderWare/RpUVAnim: fn_804549DC's eight-slot scan under optimisation pragmas and
loop shapes (retail keeps each unrolled copy's pointer step: lwz 12(p); addi p,p,4)."""
SYMBOLS = {"fn_804549DC": "s32 fn_804549DC(u32 *object) {"}
L1 = """    u32 *entry = (u32 *)((u8 *)object + uvAnimMaterialOffset);
    s32 i;

    for (i = 0; i < 8; i++) {
        if (entry[2 + i] != 0) {
            return 1;
        }
    }
    return 0;
"""
L2 = """    u32 *entry = (u32 *)((u8 *)object + uvAnimMaterialOffset);
    s32 i;

    for (i = 0; i < 8; i++) {
        if (entry[2] != 0) {
            return 1;
        }
        entry++;
    }
    return 0;
"""
L3 = """    u32 *entry = (u32 *)((u8 *)object + uvAnimMaterialOffset);
    s32 i;

    for (i = 0; i < 8; i++, entry++) {
        if (entry[2] != 0) {
            return 1;
        }
    }
    return 0;
"""
L4 = """    u32 **anim = (u32 **)((u8 *)object + uvAnimMaterialOffset + 8);
    s32 i;

    for (i = 0; i < 8; i++) {
        if (*anim++ != NULL) {
            return 1;
        }
    }
    return 0;
"""
L5 = """    u32 *entry = (u32 *)((u8 *)object + uvAnimMaterialOffset);
    s32 i = 8;

    do {
        if (entry[2] != 0) {
            return 1;
        }
        entry++;
    } while (--i);
    return 0;
"""
HAND = """    u32 *entry = (u32 *)((u8 *)object + uvAnimMaterialOffset);
    if (entry[2] != 0) return 1;
    entry++;
    if (entry[2] != 0) return 1;
    entry++;
    if (entry[2] != 0) return 1;
    entry++;
    if (entry[2] != 0) return 1;
    entry++;
    if (entry[2] != 0) return 1;
    entry++;
    if (entry[2] != 0) return 1;
    entry++;
    if (entry[2] != 0) return 1;
    entry++;
    if (entry[2] != 0) return 1;
    return 0;
"""
PRAGMAS = ["", "#pragma opt_propagation off\n", "#pragma opt_strength_reduction off\n", "#pragma opt_loop_invariants off\n",
           "#pragma opt_common_subs off\n", "#pragma opt_lifetimes off\n", "#pragma peephole off\n", "#pragma scheduling off\n",
           "#pragma opt_unroll_loops on\n", "#pragma opt_unroll_loops off\n", "#pragma opt_dead_code off\n",
           "#pragma opt_strength_reduction_strict on\n", "#pragma opt_vectorize_loops off\n", "#pragma optimization_level 3\n",
           "#pragma optimization_level 2\n", "#pragma opt_unroll_loops on\n#pragma opt_strength_reduction off\n",
           "#pragma opt_unroll_loops on\n#pragma opt_propagation off\n", "#pragma opt_unroll_loops on\n#pragma opt_loop_invariants off\n",
           "#pragma optimize_for_size off\n", "#pragma opt_findoptimalunrollfactor on\n"]
REPL = {}
SRC = open("src/RenderWare/RpUVAnim.c", newline="").read().replace("\r\n", "\n")
a = SRC.index("s32 fn_804549DC(u32 *object) {")
FN = SRC[a:SRC.index("\n}\n", a) + 3]
for pn, pr in enumerate(PRAGMAS):
    for ln, body in (("L1", L1), ("L2", L2), ("L3", L3), ("L4", L4), ("L5", L5), ("HAND", HAND)):
        REPL["p%d_%s_%s" % (pn, ln, pr.strip().replace("#pragma ", "").replace("\n", "+").replace(" ", "_")[:40])] = [
            (FN, pr + "s32 fn_804549DC(u32 *object) {\n" + body + "}\n")]
SCORE = ["fn_804549DC"]
