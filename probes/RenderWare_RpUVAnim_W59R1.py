"""Wave 59 (R1), RpUVAnim fn_80453E24 (the stream write): what keeps the unrolled pointer steps.
GC/2.7's add propagation (0x56C480, run again after the loop transformations) folds a step
`ADDI p,p,4` into the next copy's `LWZ 8(p)` when EVERY use of the step can take the offset (d-form
loads/stores on p, ADDI p,imm; the callbacks at 0x56CC00/0x56C7D0). A dead `x = (u32)p & 1` is a use
it cannot fold; under opt_dead_assignments off it survives copy propagation and dead-code removal
and only the register allocator deletes it, so it costs no instruction. Each variant undoes one
part of the committed form; the comment gives rows and the unit's @N labels (retail .sbss2 @140,
.sdata2 @228 @229 before fn_8045462C's @334). Run with
python tools/pprobe.py -u RenderWare/RpUVAnim -p RenderWare_RpUVAnim_W59R1"""
SCORE = ["fn_80453E24"]
_src = open("src/RenderWare/RpUVAnim.c", "rb").read().decode().replace("\r\n", "\n")
DEAD = "            unused = (u32)(slots + i) & 1;\n"
PRAGMA = "#pragma push\n#pragma opt_dead_assignments off\nvoid *fn_80453E24("
assert DEAD in _src and PRAGMA in _src
def dead(stmt, decl=None):
    pairs = [(DEAD, stmt)]
    if decl:
        pairs.append(("    u32 unused;\n", decl))
    return pairs
LOOP = """    for (i = 0; i < 8; i++) {
        if (slots[2 + i] != 0) {
            unused = (u32)(slots + i) & 1;
            mask |= 1 << i;
            size += 0x20;
        }
    }
"""
assert LOOP in _src
REPL = {
    "committed": [],                                                  # 0 rows, @140 @228 @229
    # wave 58's form: the steps fold into the offsets (6 rows, 96 instructions)
    "no_unused": dead(""),
    # the pragma off: the dead AND is removed before add propagation and the steps fold (6)
    "pragma_on": [(PRAGMA, "#pragma push\nvoid *fn_80453E24(")],
    # after the if: steps kept and registers right, but the AND sits in the step's block, which
    # pass-0 scheduling then orders (AND, step p, load, step i), and the peephole that sinks the
    # steps (0x502500) leaves p before i (6 rows: retail has i before p in copies 2-4)
    "after_if": [(LOOP, LOOP.replace(DEAD, "") .replace("        }\n    }\n", "        }\n" + DEAD[4:] + "    }\n"))],
    # uses add propagation CAN fold: a copy (propagated away) or an address (an ADDI use): 6 rows
    "copy": dead("            last = slots + i;\n", "    u32 *last;\n"),
    "address": dead("            last = &slots[2 + i];\n", "    u32 *last;\n"),
    # other unfoldable dead uses: 0 rows each; the difference costs one more @N (@141 @229 @230)
    "shift": dead("            unused = (u32)(slots + i) >> 2;\n"),
    "null_test": dead("            unused = slots + i == NULL;\n"),
    "difference": dead("            unused = (u32)(slots + i) - (u32)slots;\n"),
    # a walked pointer with the same dead use: 0 rows but one @N short (@139 @227 @228)
    "walker": [(LOOP, """    for (i = 0; i < 8; i++) {
        if (entry[2] != 0) {
            unused = (u32)entry & 1;
            mask |= 1 << i;
            size += 0x20;
        }
        entry++;
    }
"""), ("    u32 *slots = (u32 *)(object + uvAnimMaterialOffset);\n    u32 mask = 0;\n    u32 size = 4;\n    u32 i;\n",
       "    u32 *slots = (u32 *)(object + uvAnimMaterialOffset);\n    u32 mask = 0;\n    u32 size = 4;\n    u32 *entry;\n    u32 i;\n"),
     ("    u32 unused;\n\n", "    u32 unused;\n\n    entry = slots;\n")],
}
