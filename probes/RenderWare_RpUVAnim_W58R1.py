"""Wave 58 (R1), RpUVAnim fn_80453E24 (the stream write, 6 rows): what keeps the unrolled copies'
pointer steps. Traced with build-time breakpoints on GC/2.7's pass entries: the four copies come
from the loop transformations (0x573AB0, the ppc counter-loop unroller: ppc_unroll_* pragmas set
the factor, opt_unroll_* do nothing), and the global optimizer then always runs copy propagation
and add propagation again (0x500633/0x50063B, whenever a loop was transformed); that add
propagation folds the steps (lwz 12/16/20(p), one addi p,p,16). Every variant below keeps the
steps but pays for it, or is folded. Run with
python tools/pprobe.py -u RenderWare/RpUVAnim -p RenderWare_RpUVAnim_W58R1"""
SCORE = ["fn_80453E24"]
SIG = "void *fn_80453E24(void *stream, u32 length, u8 *object)\n{"
_src = open("src/RenderWare/RpUVAnim.c", "rb").read().decode().replace("\r\n", "\n")
_a = _src.index(SIG); _e = _src.index("\n}\n", _a) + 3
_F = _src[_a:_e]
LOOP = """    for (i = 0; i < 8; i++) {
        if (slots[2 + i] != 0) {
            mask |= 1 << i;
            size += 0x20;
        }
    }
"""
HELP = """static inline u32 *UVAnimNextSlot(u32 *slot) {
    return slot + 1;
}

static inline s32 UVAnimSlotUsed(u32 *slot) {
    slot += 2;
    return *slot != 0;
}

"""
def v(loop, decl="    u32 *entry = slots;\n", prs=(), helpers=False):
    f = _F.replace("    u32 i;\n", "    u32 i;\n" + decl).replace(LOOP, loop)
    assert f != _F
    if prs:
        f = "#pragma push\n" + "".join("#pragma %s\n" % p for p in prs) + f + "#pragma pop\n"
    return [(_F, (HELP if helpers else "") + f)]
def w(*prs):
    return [(_F, "#pragma push\n" + "".join("#pragma %s\n" % p for p in prs) + _F + "#pragma pop\n")]
COPY = """    for (i = 0; i < 8; i++) {
        u32 *e = entry;
        if (e[2] != 0) {
            mask |= 1 << i;
            size += 0x20;
        }
        entry = e + 1;
    }
"""
NEXT = """    for (i = 0; i < 8; i++) {
        if (entry[2] != 0) {
            mask |= 1 << i;
            size += 0x20;
        }
        entry = UVAnimNextSlot(entry);
    }
"""
USED = """    for (i = 0; i < 8; i++) {
        if (UVAnimSlotUsed(entry)) {
            mask |= 1 << i;
            size += 0x20;
        }
        entry++;
    }
"""
DUP = """    for (i = 0; i < 8; i++) {
        if (entry[2] != 0) {
            mask |= 1 << i;
            size += 0x20;
            entry++;
        } else {
            entry++;
        }
    }
"""
REPL = {
    "committed": [],
    # the unroller is the ppc one: no unrolling (31 rows) or eight copies (66); opt_unroll_loops off: 6
    "ppc_unroll_limit_0": w("ppc_unroll_instructions_limit 0"),
    "ppc_unroll_limit_200": w("ppc_unroll_instructions_limit 200"),
    "opt_unroll_loops_off": w("opt_unroll_loops off"),
    # a copy of the walker per copy under opt_propagation off: the mr use stops add propagation and
    # every step stays, but the two pointers are not coalesced (addi r4,r7,4; mr r7,r4 per copy) and
    # the second loop starts its pointer as slots + 4 * i: 25 rows (19 without the pragma: folded)
    "copy_walker_noprop": v(COPY, prs=("opt_propagation off",)),
    # the step through an inline function under opt_propagation off: the same mr per copy (25)
    "inline_step_noprop": v(NEXT, prs=("opt_propagation off",), helpers=True),
    # an inline test that moves its own parameter: folded again (19)
    "inline_test": v(USED, helpers=True),
    # the step on both paths: two definitions reach the next copy, the steps stay, but twice, with a
    # branch round the second (27)
    "step_both_paths": v(DUP),
}
