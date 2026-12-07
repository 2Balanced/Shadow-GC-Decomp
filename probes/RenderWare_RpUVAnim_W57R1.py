"""Wave 57 (R1), RpUVAnim fn_80453E24 at optimization level 1: the four copies by hand under a
count of two (level 1 keeps each pointer step in its own block), with and without loop pragmas."""
import os, itertools
SCORE = ["fn_80453E24"]
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "RenderWare", "RpUVAnim.c"), encoding="utf-8").read()
SIG = "void *fn_80453E24(void *stream, u32 length, u8 *object)\n{"
_a = _src.index(SIG); _e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
LOOP = """    for (i = 0; i < 8; i++) {
        if (slots[2 + i] != 0) {
            mask |= 1 << i;
            size += 0x20;
        }
    }
"""
COPY = "        if (entry[2] != 0) {\n            mask |= 1 << i;\n            size += 0x20;\n        }\n        i++;\n        entry++;\n"
def hand(loop, decl="    u32 *entry = slots;\n    s32 n;\n"):
    return FN.replace("    u32 i;\n", "    u32 i;\n" + decl).replace(LOOP, loop % {"c": COPY * 4})
LOOPS = {
    "fordn": "    i = 0;\n    for (n = 2; n != 0; n--) {\n%(c)s    }\n",
    "forup": "    i = 0;\n    for (n = 0; n < 2; n++) {\n%(c)s    }\n",
    "plain": "    for (i = 0; i < 8; i++) {\n        if (entry[2] != 0) {\n            mask |= 1 << i;\n            size += 0x20;\n        }\n        entry++;\n    }\n",
    "orig": LOOP,
}
PR = ["opt_unroll_loops on", "opt_strength_reduction on", "opt_loop_invariants on", "opt_propagation on",
      "opt_common_subs on", "opt_lifetimes on"]
def wrap(f, prs, lv):
    h = "#pragma push\n#pragma optimization_level %d\n" % lv
    for p in prs:
        h += "#pragma %s\n" % p
    return h + f + "#pragma pop\n"
REPL = {}
for k, l in LOOPS.items():
    f = hand(l)
    for lv in (1,):
        REPL["%s_L%d" % (k, lv)] = [(FN, wrap(f, [], lv))]
        for i, p in enumerate(PR):
            REPL["%s_L%d_p%d" % (k, lv, i)] = [(FN, wrap(f, [p], lv))]
        REPL["%s_L%d_all" % (k, lv)] = [(FN, wrap(f, PR, lv))]
