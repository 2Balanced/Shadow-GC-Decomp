"""cftcnv wave 65 (S1), round c: fn_804091B4 on W64C8a's vy_k (probes/CRI_cftcnv_W65S1b.py).

Finding (tools/spillsim.py on vy_k's traced IR, build/t/split.py, gsim.py): in the final round the
push order retail needs is t16..out0 in index order in the second simplify pass with zero last;
t15 (and every block temporary) must not be pushed in the first pass, and t15's own degree (r0,
r1, r5, zero and the 25 other block values = 29) can only fall to 28 if t15 loses one of them.
The r0 edge comes from one instruction only, `add t15, tbl, t16; lfs f9, 0x4(t15)` (the single
base use of r15 in retail's body); with that web in a variable of its own (t15a) and the C load
`t16 = *ys` (whose web ends where `add t16, tbl, t15` redefines t16) in another (t16a), both
numbered above t25, the simulation gives retail's registers for every value of the block loop
(26 values, zero r0, t15..t28 and the pointers) - 11 wrong, all entry-block temporaries.
The real traced IR of s1a confirms it (spillsim on build/t/s1a.c: 11, the same 11).

Also (tools/schedsim.py on variants, build/t/vy_k[B-M].c): an `addi X, X, imm` in the block is
moved before scheduling to just ahead of the next instruction that reads X, or to the end of the
block (retail keeps `addi out1` between `addi ys` and `subf ys`; every compiled form so far puts
it last); a self-move `mr X, X` after it is such a reader and is deleted by the allocator's
coalescing (a copy into itself).  And the opening loads as C let pass 0 issue *pv0's load
before *pu0's (t22 is on the critical path); as asm instructions they stay in retail's order."""
import os
_W = os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cftcnv_W65S1b.py")
_g = {"__file__": _W}
exec(open(_W, encoding="utf-8").read(), _g)
F, PRAG, rep = _g["F"], _g["PRAG"], _g["rep"]
SCORE = ["fn_804091B4"]
VYK = _g["VYK"]
OLD, NEW = VYK[0]


def ed(text, pairs):
    for a, b in pairs:
        assert text.count(a) == 1, (a, text.count(a))
        text = text.replace(a, b)
    return text


SPLIT = [
    ("    register Uint32 *out0;\n", "    register Sint32 t16a;\n    register Sint32 t15a;\n    register Uint32 *out0;\n"),
    ("                rlwinm t19, t16, 20, 20, 27\n                clrlslwi t25, t16, 24, 4\n",
     "                rlwinm t19, t16a, 20, 20, 27\n                clrlslwi t25, t16a, 24, 4\n"),
    ("                rlwinm t15, t16, 12, 20, 27\n                rlwinm t21, t16, 28, 20, 27\n",
     "                rlwinm t15, t16a, 12, 20, 27\n                rlwinm t21, t16a, 28, 20, 27\n"),
    ("                add t15, tbl, t16\n", "                add t15a, tbl, t16\n"),
    ("                lfs f9, 0x4(t15)\n", "                lfs f9, 0x4(t15a)\n"),
]
LOADS_C = [("            t16 = *ys;\n", "            t16a = *ys;\n")]
LOADS_ASM = [("            t16 = *ys;\n            t9 = *pu0;\n            t22 = *pv0;\n            asm volatile {\n                dcbz out0, zero\n",
              "            t16a = *ys;\n            asm volatile {\n                lhz t9, 0x0(pu0)\n                lhz t22, 0x0(pv0)\n                dcbz out0, zero\n")]
SELFMV = [("                addi ys, ys, 0x4\n                addi out1, out1, 0x40\n                subf ys, ystr2, ys\n",
           "                addi ys, ys, 0x4\n                mr ys, ys\n                addi out1, out1, 0x40\n                mr out1, out1\n                subf ys, ystr2, ys\n")]


def V(*parts):
    pairs = []
    for p in parts:
        pairs += p
    return [(OLD, ed(NEW, pairs))]


REPL = {
    "vy_k": VYK,
    # body splits + opening loads t9/t22 in the asm + self-moves pinning addi out1 (spillsim: 11,
    # the entry block's temporaries)
    "s1a": V(SPLIT, LOADS_ASM, SELFMV),
}

# The shift pairs the peephole forwards inside one block (extrwi t9 + slwi t18, t9; clrlwi t23 +
# slwi t17, t23; clrlwi t15 + slwi t17, t15): C5's empty loop between asm statements (wave 61)
# ends the block after each first shift.  spillsim on the traced IR: the same 11 wrong colours.
BOUND = [
    ("    Sint32 kk, kd;\n", "    Sint32 kk, kd, k;\n"),
    ("                extrwi t9, t16, 8, 8\n                slwi t18, t9, 4\n",
     "                extrwi t9, t16, 8, 8\n            }\n            for (k = 0; k < 1; k++) {}\n            asm volatile {\n                slwi t18, t9, 4\n"),
    ("                clrlwi t23, t22, 24\n",
     "                clrlwi t23, t22, 24\n            }\n            for (k = 0; k < 1; k++) {}\n            asm volatile {\n"),
]
REPL["s1b"] = V(SPLIT, LOADS_ASM, SELFMV, BOUND)

# RESULTS (pprobe rows, fn_804091B4; stopped by the coordinator after C8's match, 2 compiles used)
#   s1a  35 rows (370 of 370 instructions).  The block body's registers and order are retail's:
#        the t15a/t16a splits give every body colour; `lhz t9/t22` in the asm keep *pu0 before
#        *pv0; `mr ys, ys` / `mr out1, out1` (deleted by coalescing) keep `addi out1` between
#        `addi ys` and `subf ys`.  Left: the 3 forwarded shift pairs, the GQR save order (4),
#        the entry block (about 28) and the operand order of pv1/pu1's add (2).
#   s1b  32 rows: s1a + BOUND; the 3 shift pairs are retail's.  Left (build/t/wdiff.py, word
#        level): GQR save order (ours mfspr, lis, li, stw, oris, mtspr; retail mfspr, li, lis,
#        oris, stw, mtspr), the entry block's order and colours (rows 38-65, 71), and
#        `add r29, r11, r9` / `add r30, r10, r9` where retail has `add r29, r9, r11` (cpw step
#        first).
# Not compiled (schedsim / spillsim what-ifs only):
#   - IV sinking is not an optimizer pass: `#pragma opt_strength_reduction / opt_loop_invariants /
#     opt_lifetimes / opt_propagation / opt_dead_code / opt_common_subs off` each leave
#     `addi out1` last in block 6's pass-0 input (build/t/vy_kP.c); moving the increment in
#     the source, its own init, removing `out1 += skip`, `la`, a separate ys and C increments do
#     too (vy_kB..L).  A reader right after it (`mr out1, out1`) is what keeps it in place.
#   - Entry block colours (build/t/entry.py + st21/st23/st24/st25: schedsim pass 0 of B2 fed to
#     spillsim, with the body splits): vy_k's statement order 11 wrong; best statement order
#     alone 8; w = dst->f0C as a local (declared between cpw and p) + `cpw = dst->f10; cpw /= 2;`
#     5 (st24); adding skip's addze into skip (`skip = (arg->f0C - w) / 4; skip <<= 4;`) and a
#     declaration order of p, w, cpw, skip, ypw: 2 wrong (st25, after 3 s), with statement
#     order zero, w, skip, u, v, ypw, bh, ys, bw, p, out0, cpw, out1, y.  The 2 left: bw's
#     srawi (r4, retail r8) and skip's subf (r6, retail r4).  LEAD, never compiled.
