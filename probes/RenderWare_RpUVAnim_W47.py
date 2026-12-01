"""Wave 47 (r3), RpUVAnim fn_80453E24: hand-written copies under a count of two at levels 2-4,
with optimizer pragmas (alone and in pairs) to keep the pointer steps unfolded."""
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
    "comma": "    for (i = 0; i < 8; i++, entry++) {\n        if (entry[2] != 0) {\n            mask |= 1 << i;\n            size += 0x20;\n        }\n    }\n",
}
PR = ["opt_common_subs off", "opt_loop_invariants off", "opt_lifetimes off", "opt_dead_assignments off",
      "opt_propagation off", "opt_strength_reduction off", "opt_dead_code off", "peephole off",
      "opt_strength_reduction_strict on", "opt_unroll_loops on", "opt_pointer_analysis on"]
def wrap(f, prs, lv):
    h = "#pragma push\n"
    if lv:
        h += "#pragma optimization_level %d\n" % lv
    for p in prs:
        h += "#pragma %s\n" % p
    return h + f + "#pragma pop\n"
REPL = {}
for k, l in LOOPS.items():
    f = hand(l)
    for lv in (0, 2, 3):
        REPL["%s_L%d" % (k, lv)] = [(FN, wrap(f, [], lv))]
        for i, p in enumerate(PR):
            REPL["%s_L%d_p%d" % (k, lv, i)] = [(FN, wrap(f, [p], lv))]
        for i, j in itertools.combinations(range(len(PR)), 2):
            REPL["%s_L%d_p%d_%d" % (k, lv, i, j)] = [(FN, wrap(f, [PR[i], PR[j]], lv))]
