"""Wave 64 (C3): fn_803C4D3C only, from C9's straight port of fn_803C4ADC's matching form (c3p in
probes/CRI_adx_adpcm_W63C9.py: 96 rows, 187 instructions).  spillsim/schedsim on c3p (build/t/w1..w6.py,
s1*.py): three things separate c3p from retail, each modelled to 0 wrong registers together:
 (1) block 1, pass 0: nblk's srawi must come after add's entry load and before s2L's load (v81 then
     takes r12, retail's); it loses the integer slot to the class-0 MRs of src, dstL and dstR (one
     cycle late).  A use of src, dstL or dstR in block 1 (even a dead one, which pass 0 still sees)
     gives that MR height 2, places it early and leaves the srawi its slot (schedsim harness).
 (2) add needs one more (degree-only) neighbour: a coalesced copy live just after add's load
     (spillsim phantom, any point from add's load on).  A copy live through the loop breaks it (33+).
 (3) the third prediction: a DEAD use of its sum (k0 * s2L + k1 * s1L) in a later block (the
     liveness is computed before the allocator deletes dead code, so the sum is live to the end of
     block 25 and meets the shift): product and shift then have equal degrees and the lower-numbered
     product is pushed first, the shift coloured first (retail r20/r27).  The sum's number does
     not matter; a dead use of the SHIFT works only with the product numbered below it.
"""
import os
SCORE = ["fn_803C4D3C"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_ns = {"__file__": os.path.join(_root, "probes", "CRI_adx_adpcm_W63C9.py")}
exec(compile(open(_ns["__file__"], encoding="utf-8").read(), _ns["__file__"], "exec"), _ns)
F2 = _ns["F2"]
C3P = _ns["C3P"]


def rp(f, pairs):
    for a_, b_ in pairs:
        assert a_ in f, a_
        f = f.replace(a_, b_, 1)
    return f


NBLK = "    nblk = nsmpl / 2;\n"
T3 = "            s1L = dL * scaleL + ((k0 * s2L + k1 * s1L) >> 12);\n            CLIP16(s1L);\n"
assert NBLK in C3P and T3 in C3P
REPL = {"c3p": [(F2, C3P)]}
# Round 1: does a dead assignment reach pass 0 / the allocator?
# (1) a dead read of dstL in block 1 (into dL, whose entry value is dead: its next definition is in the loop)
R1_1 = rp(C3P, [(NBLK, NBLK + "    dL = (s32)dstL;\n")])
# (3) the sum into v1R (dead between the first stores and the second mix), read by a dead copy into dL
R1_3 = rp(C3P, [(T3, "            s1L = dL * scaleL + ((v1R = k0 * s2L + k1 * s1L) >> 12);\n"
                     "            CLIP16(s1L);\n            dL = v1R;\n")])
REPL["r1_dead1"] = [(F2, R1_1)]
REPL["r1_dead3"] = [(F2, R1_3)]
REPL["r1_dead13"] = [(F2, rp(R1_1, [(T3, "            s1L = dL * scaleL + ((v1R = k0 * s2L + k1 * s1L) >> 12);\n"
                                         "            CLIP16(s1L);\n            dL = v1R;\n")]))]
# RESULTS round 1: r1_dead1 159 (188 instructions: dL's dead entry definition renumbers dL's webs), r1_dead3 96,
# r1_dead13 159.  alloctrace --ir: neither dead COPY reaches the allocator (removed before pass 0).
# Round 2: dead definitions that are not copies.
T3S = "            s1L = dL * scaleL + ((v1R = k0 * s2L + k1 * s1L) >> 12);\n            CLIP16(s1L);\n"
for nm, e in (("add1", "(s32)dstL + 1"), ("ld", "*dstL"), ("and", "(s32)dstL & 0xF")):
    REPL["r2_d1_" + nm] = [(F2, rp(C3P, [(NBLK, NBLK + "    dL = %s;\n" % e)]))]
for nm, e in (("add1", "v1R + 1"), ("shr", "v1R >> 1"), ("and", "v1R & 0xF"), ("li", "0")):
    REPL["r2_d3_" + nm] = [(F2, rp(C3P, [(T3, T3S + "            dL = %s;\n" % e)]))]
# RESULTS round 2: r2_d1_add1 159, r2_d1_ld 163, r2_d1_and 159; r2_d3_add1 96, r2_d3_and 96, r2_d3_li 96, r2_d3_shr 97.
# alloctrace --ir: only the dead LOAD (r2_d1_ld) and the dead SRAWI (r2_d3_shr) reach the allocator; the back end's
# dead-code pass removes dead copies, adds, ands and lis.  The srawi defines XER[CA], so the allocator keeps it
# and it is emitted (srawi r27,r27,1: not usable); the load defines a GPR only and the allocator deletes it (no
# code).  r2_d1_ld's block 1 (pass 0) puts dstL's MR early and the srawi before the history loads, as modelled;
# its rows come from dL's dead entry web (a dead initialiser renumbers dL's webs, and the mr goes).
# Round 3: the dead load into a local of its own, declared first (numbered above every other declared local, so
# their numbers keep), at the entry (1), and as the dead use of the third prediction's sum (3).
DECL0 = "    int zero = 0;\n"
assert DECL0 in C3P
def d1(f, base="dstL", var="dd"):
    return rp(f, [(DECL0, "    s32 %s;\n" % var + DECL0), (NBLK, NBLK + "    %s = *%s;\n" % (var, base))])
REPL["r3_d1"] = [(F2, d1(C3P))]
REPL["r3_d1_src"] = [(F2, d1(C3P, "src"))]
REPL["r3_d1_dstR"] = [(F2, d1(C3P, "dstR"))]
def d3(f, var="dd"):
    # the sum in v1R, read by a dead load through it after s1L's clamp (block 31)
    return rp(f, [(T3, T3S + "            %s = *(s16 *)v1R;\n" % var)])
REPL["r3_d3"] = [(F2, d3(rp(C3P, [(DECL0, "    s32 dd;\n" + DECL0)])))]
REPL["r3_d13"] = [(F2, d3(d1(C3P)))]
# RESULTS round 3: r3_d1 124, r3_d1_src 96, r3_d1_dstR 124, r3_d3 96, r3_d13 124 (187 instructions).
# alloctrace --ir: the dead loads reach the allocator (its build deletes them after liveness), r3_d13's block 1
# has the modelled pass-0 order (dstL's MR early, the srawi before the history loads) and the third prediction
# pair is right; spillsim --show r3_d13: 23 wrong, all from add (v42 r24, retail r0).
# Model (build/t/w8..w16.py on r3_d13's IR): the allocator's build deletes dead instructions, so a dead load
# or dead copy gives add nothing; what works is a second COALESCED copy of histL that carries the load of s2L
# and is defined after the load of s1L (inL then ends at s1L's load; a copy that overlaps inL interferes with
# it and is not coalesced), or the same on the right (s2R through a copy of histR made after s1R's load).
# Its effect: +1 degree for key, mul, add, nblk, k1 and the two lis temporaries.
# Round 4: the second copy as a second web of inL / inR (a reassignment between the two loads).
L2 = "    s1L = inL[0];\n    s2L = inL[1];\n"
R2 = "    s1R = inR[0];\n    s2R = inR[1];\n"
D13 = REPL["r3_d13"][0][1]
assert L2 in D13 and R2 in D13
REPL["r4_webL"] = [(F2, rp(D13, [(L2, "    s1L = inL[0];\n    inL = (s16 *)((u8 *)histL - zero);\n    s2L = inL[1];\n")]))]
REPL["r4_webR"] = [(F2, rp(D13, [(R2, "    s1R = inR[0];\n    inR = (s16 *)((u8 *)histR - zero);\n    s2R = inR[1];\n")]))]
# RESULTS round 4: r4_webL 124, r4_webR 124: the second `histL - zero` is a common subexpression of the
# first: one MR (now v74, inL's numbering moves to the later-lifetime band) carries both loads.
# Round 5: a second expression that is not a common subexpression of the first (+ instead of -).
REPL["r5_webL"] = [(F2, rp(D13, [(L2, "    s1L = inL[0];\n    inL = (s16 *)((u8 *)histL + zero);\n    s2L = inL[1];\n")]))]
REPL["r5_webR"] = [(F2, rp(D13, [(R2, "    s1R = inR[0];\n    inR = (s16 *)((u8 *)histR + zero);\n    s2R = inR[1];\n")]))]
# RESULTS round 5: r5_webL 124, r5_webR 124: `(u8 *)histL + zero` folds into the load's base (no MR; s2L is
# loaded through histL itself, the model's 23-wrong case).
# Round 6: the second copy as an element-scaled difference (histL - zero), not a common subexpression of the
# byte difference.
REPL["r6_webL"] = [(F2, rp(D13, [(L2, "    s1L = inL[0];\n    inL = histL - zero;\n    s2L = inL[1];\n")]))]
# RESULTS round 6: r6_webL 131 (190 instructions): the scaled zero is not folded (li, slwi, subf survive).
# Round 7: the second copy made from hL (a different operand, so no common subexpression).
REPL["r7_webL"] = [(F2, rp(D13, [(L2, "    s1L = inL[0];\n    inL = (s16 *)((u8 *)hL - zero);\n    s2L = inL[1];\n")]))]
REPL["r7_webR"] = [(F2, rp(D13, [(R2, "    s1R = inR[0];\n    inR = (s16 *)((u8 *)hR - zero);\n    s2R = inR[1];\n")]))]
# RESULTS round 7: r7_webL 124, r7_webR 124: (u8 *)hL - zero is the same common subexpression (hL is histL).
# schedsim (build/t/s2_exp.py): a separate copy for s2L's load is placed by pass 0 at cycle 5-6, before s1L's
# load, so it would overlap inL (no coalescing) whatever its source position; only a dependence on s1L's load
# could hold it back.
# Round 8: C9's addr_pa (W63C9, 8 rows: the nblk sum and the third prediction pair) with this wave's pieces.
PA = _ns["REPL"]["addr_pa"][0][1]
REPL["pa"] = [(F2, PA)]
# pa (C9's addr_pa, recorded there: 8 rows): spillsim --show 2 wrong (the third prediction's product v128
# r20 / shift v132 r26, retail r27 / r20), and the nblk sum v74 (no retail mapping in spillsim; r18,
# retail r12): its srawi is placed last in pass 0 (after every history load).
PDECL = "    s32 s2L;\n"
assert PDECL in PA and T3 in PA and NBLK in PA
def pa_dd(f):
    return "#pragma opt_dead_assignments off\n" + rp(f, [(PDECL, "    s32 dd;\n" + PDECL)]) + "#pragma opt_dead_assignments reset\n"
REPL["r8_pa_d3"] = [(F2, pa_dd(rp(PA, [(T3, T3S + "            dd = *(s16 *)v1R;\n")])))]
REPL["r8_pa_d13"] = [(F2, pa_dd(rp(PA, [(T3, T3S + "            dd = *(s16 *)v1R;\n"), (NBLK, NBLK + "    dd = *dstL;\n")])))]
# RESULTS round 8: r8_pa_d3 136, r8_pa_d13 141 (188 instructions): opt_dead_assignments off on addr_pa moves
# every saved register (s2L r30 for r12, dR..s2R two low); not this way.
# Round 9: r3_d13 (dead dstL load + dead sum use, on c3p) with C9's pa (add read through a pointer, so its value
# is a back-end temporary numbered after k0/k1's extsh; C9 round 7: c3p's add needs exactly that).
KEYU = "        *key = *key * mul + add;\n"
assert D13.count(KEYU) == 2
HRD = "    s16 *hR;\n"
assert HRD in D13
REPL["r9_pa_last"] = [(F2, rp(D13, [(HRD, HRD + "    const s16 *pa = &add;\n")]).replace(KEYU, KEYU.replace("add;", "*pa;")))]
REPL["r9_pa_first"] = [(F2, rp(D13, [("    s32 dd;\n", "    const s16 *pa = &add;\n    s32 dd;\n")]).replace(KEYU, KEYU.replace("add;", "*pa;")))]
# RESULTS round 9: r9_pa_last 90, r9_pa_first 90 (188 instructions): add becomes a back-end temporary (v88), but
# its hoisted load is issued last in block 1 (after the history loads): k0 r31, k1 r12, add r10, every
# loop value two low.  Model on r3_d13's IR (build/t/w19.py, w20.py): add renumbered to any node above k0/k1's
# extsh temporaries (@147/@146 = v74/v75) up to v128 gives retail's allocation; also as a NEW node v76+ made by a
# copy right after add's entry load (then the parameter's load and the copy both take r0: the mr vanishes); the
# copy three or more instructions later leaves the load in r12/r23 (an extra mr).
# Round 10: add's value as an optimizer temporary: a loop-invariant `add - zero` (hoisted, folded to a copy).
REPL["r10_addz"] = [(F2, D13.replace(KEYU, KEYU.replace("add;", "(add - zero);")))]
# RESULTS round 10: r10_addz 124: identical IR to r3_d13 (the folded copy of a temporary is propagated away:
# the key update adds v42).  Only a VARIABLE's copy survives as an MR (inL), and a declared local or a later
# web is numbered below k0/k1's @ temporaries (model: v63..v75 -> 4..8 wrong).
# Round 11: the second copy of histL for s2L's load (the model's 0-wrong form), as a second web of inL whose
# expression is not a common subexpression of the first (zero + zero folds to 0 in the back end).
REPL["r11_zz"] = [(F2, rp(D13, [(L2, "    s1L = inL[0];\n    inL = (s16 *)((u8 *)histL - (zero + zero));\n    s2L = inL[1];\n")]))]
# RESULTS round 11: r11_zz 124: the second web's copy is propagated (s2L loads through histL itself, as r5).
# Model (build/t/s3_exp.py, w17.py, w21.py): a variable copy whose only use is outside block 1 is issued by
# pass 0 right after add's load (cycle 15), so a copy of histL/histR overlaps inL/inR and is not coalesced.  But
# nsmpl's group (r4) has no other copy: a declared n2 = nsmpl - zero, returned at the end, takes over from
# nsmpl at its MR, is coalesced wherever it lands, and is the phantom (a coalesced copy live from just after
# add's load): add +1 (and key, mul, nblk, k1, the lis temporaries), loop values unchanged (n2 for nsmpl).
RET = "    return nsmpl;\n"
assert RET in D13
REPL["r12_n2a"] = [(F2, rp(D13, [("    s32 dd;\n", "    s32 n2;\n    s32 dd;\n"), (NBLK, NBLK + "    n2 = nsmpl - zero;\n"),
                                  (RET, "    return n2;\n")]))]
REPL["r12_n2b"] = [(F2, rp(D13, [("    s32 dd;\n", "    s32 n2;\n    s32 dd;\n"), (R2, R2 + "    n2 = nsmpl - zero;\n"),
                                  (RET, "    return n2;\n")]))]
# RESULTS round 12: r12_n2a 96, r12_n2b 96 (187 instructions): nsmpl's own node goes (its last use is in block
# 1, so nblk and the copy read r4 directly) and n2 (v63, coalesced into r4) only replaces it: add's degree is
# unchanged.  n2's MR is issued at 15 (as modelled), and pass 0 now puts nblk's srawi after s1L's load; --what
# on r12_n2a: a coalesced copy live after block 1 ins 12..24 still gives 0 wrong.
# Numbering bands (research notes, wave 57 RwCamera): declared, later webs, common subexpressions (@), FIELDS
# OF STRUCT LOCALS KEPT IN REGISTERS, back-end temporaries.  A field is the band w19.py wants for add (above
# k0/k1's @147/@146, below the back-end temporaries: model 0 wrong).
# Round 13: add's value in a register-kept struct field: loaded into it through pa (no parameter node, the
# load itself defines the field), or copied from the parameter.
SF = "    struct { s32 v; } ad;\n"
REPL["r13_sf_pa"] = [(F2, rp(D13, [("    s32 dd;\n", "    const s16 *pa = &add;\n" + SF + "    s32 dd;\n"),
                                    (NBLK, "    ad.v = *pa;\n" + NBLK)]).replace(KEYU, KEYU.replace("add;", "ad.v;")))]
REPL["r13_sf"] = [(F2, rp(D13, [("    s32 dd;\n", SF + "    s32 dd;\n"),
                                 (NBLK, "    ad.v = add;\n" + NBLK)]).replace(KEYU, KEYU.replace("add;", "ad.v;")))]
# RESULTS round 13: r13_sf_pa 4 rows (188 instructions)!  add is the field's load (@140, v81, r0); the only
# difference left is the two lis of block 1 swapped (0x6666 r21 / table r20, retail r20 / r21): spillsim --show
# 2 wrong (v122 lis 0x6666, v128 lis table; degrees 30/31, the lower-numbered 0x6666 is pushed first and
# coloured second).  r13_sf (copied from the parameter) 124: the copy is propagated, add is v42 again.
# --what on r13_sf_pa: one more neighbour for either lis (e.g. 0x6666's lis still live at the table's addi) or
# a coalesced copy live after block 1 ins 7 (the 0x6666 lis) gives 0.
# Round 14: the table address made in block 1 through src's own `tbl` (back-end temporaries are numbered in
# creation order: the table's lis then comes before the hoisted 0x6666 one).
TBLD = "    const s32 *tbl = lbl_80515A00;\n"
SFPA = REPL["r13_sf_pa"][0][1]
assert SFPA.count("lbl_80515A00[") == 2
REPL["r14_tbl_first"] = [(F2, rp(SFPA, [("    const s16 *pa = &add;\n", TBLD + "    const s16 *pa = &add;\n")]).replace("lbl_80515A00[", "tbl["))]
REPL["r14_tbl_last"] = [(F2, rp(SFPA, [("    s16 *hR;\n", "    s16 *hR;\n" + TBLD)]).replace("lbl_80515A00[", "tbl["))]
# RESULTS round 14: r14_tbl_first 131, r14_tbl_last 131 (188 instructions): tbl as a declared local moves
# every number; not this way.
# Model on r13_sf_pa's IR (build/t/w23.py): a copy of nsmpl (coalesced into r4) read by nblk's srwi/add, its MR
# anywhere from block 1 ins 1 to 6 (live across the 0x6666 lis at 7) gives retail's allocation.
# Round 15: n2 = nsmpl - zero (a declared local: its MR survives), nblk computed from it, nsmpl still returned.
REPL["r15_n2"] = [(F2, rp(SFPA, [("    const s16 *pa = &add;\n", "    s32 n2;\n    const s16 *pa = &add;\n"),
                                  (NBLK, "    n2 = nsmpl - zero;\n    nblk = n2 / 2;\n")]))]
# RESULTS round 15: r15_n2 4 (same rows): the copy is propagated into the srwi/add (only a copy used as a load
# or store base survives, like inL); n2 has no node.
# schedsim (build/t/s4..s6_exp.py) + spillsim (w24..w26.py) on r13_sf_pa: the lis pair is right when pass 0
# issues the 0x6666 addi after s1R's load (or the table's addi before it) and keeps add's load < nblk's srawi
# < s2L's load: a dead load placed in the source after the history loads (through dstL, src or dstR) gives
# that order, and the model gives retail's allocation for every such order (also a dead load through inL/inR
# right after their copies).
# Round 16: r13_sf_pa with the dead dstL read moved after the history loads.
DDL = "    dd = *dstL;\n"
assert SFPA.count(DDL) == 1 and R2 in SFPA
REPL["r16_ddlate"] = [(F2, rp(SFPA, [(DDL, ""), (R2, R2 + DDL)]))]
# RESULTS round 16: r16_ddlate 0 ROWS (188/188): MATCH.
# Round 17: the same without pieces that leave no instruction (fewer contrived lines, if they still match):
# A1 no hL/hR (final stores through histL/histR, no block-end hL/hR adds); A2 also no keepL/keepR.
M16 = REPL["r16_ddlate"][0][1]
A1 = rp(M16, [("    s16 *hL;\n", ""), ("    s16 *hR;\n", ""), ("    hL = histL;\n    hR = histR;\n", ""),
              ("        hL = (s16 *)((u8 *)hL + zero);\n", ""), ("        hR = (s16 *)((u8 *)hR + zero);\n", ""),
              ("    hL[0] = s1L;\n    hL[1] = s2L;\n    hR[0] = s1R;\n    hR[1] = s2R;\n",
               "    histL[0] = s1L;\n    histL[1] = s2L;\n    histR[0] = s1R;\n    histR[1] = s2R;\n")])
REPL["r17_a1"] = [(F2, A1)]
REPL["r17_a2"] = [(F2, rp(A1, [("    s16 *keepR;\n", ""), ("    s16 *keepL;\n", ""), ("    keepL = inL;\n", ""),
                                ("    keepR = inR;\n", ""), ("        keepL = (s16 *)((u8 *)keepL + zero);\n", ""),
                                ("        keepR = (s16 *)((u8 *)keepR + zero);\n", "")]))]
# RESULTS round 17: r17_a1 202, r17_a2 222 (187 instructions): hL/hR (and keepL/keepR) are still needed.
#
# WAVE 64 (C3) SUMMARY.  fn_803C4D3C MATCHES with r16_ddlate (src since wave 64; the unit is Matching, 4/4,
# main.dol OK).  On top of C9's c3p (fn_803C4ADC's form: both pragmas, zero, inL/keepL, inR/keepR, hL/hR,
# s2L first, scaleL before scaleR; 96 rows):
#  - add read once through `const s16 *pa = &add;` into a register-kept struct field (`ad.v = *pa;`, key
#    updates add ad.v): the field is numbered above the optimizer's @ temporaries (k0/k1's extsh), so add
#    is coloured after them (r0).  Through pa alone the load is hoisted to the end of block 1 (90 rows);
#    copied from the parameter the copy is propagated (124).
#  - `s32 dd;` (declared first) with two dead loads (opt_dead_assignments off keeps them to the allocator,
#    whose build deletes them after liveness): `dd = *dstL;` after the history loads (pass 0 of block 1:
#    nblk's srawi between add's load and s2L's, the /10 addi after s1R's load), and
#    `s1L = dL * scaleL + ((v1R = k0 * s2L + k1 * s1L) >> 12); CLIP16(s1L); dd = *(s16 *)v1R;` (the sum
#    live to the end of block 25: shift r20, product r27).
# Compiles: 38 fresh shapes (r1..r17; `pa` is C9's recorded addr_pa).
