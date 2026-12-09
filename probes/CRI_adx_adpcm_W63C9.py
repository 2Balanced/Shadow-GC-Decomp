"""Wave 63 (C9): fn_803C4D3C from wave 62's 45-row direct form (W62C3b dir_ord: s2L declared first,
scaleL right after dR, the table indexed straight from lbl_80515A00).  colsim on that graph (build/t,
cs2.py..cs4.py): add (v42) renumbered anywhere from 66.5 to 119.5 (after k0/k1's extsh, v65/v66)
leaves only v127/v131 (the third prediction's dL * scaleL and shift sum) swapped; then one fewer
neighbour for v127 among i (v52), s1R (v54), s2R (v55) (or one of the coalesced parameters
counted alone), or one more for v131, gives every register.  No single renumbering of another node
does it.  Round 1 here: give add's value a back-end temporary's number (wave 62 G2's `+ zero` under
opt_propagation off), which needs a fresh load: add's address taken so its read is a memory load
into a temporary instead of the entry's parameter load into v42."""
import os
SCORE = ["fn_803C4D3C"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
H2 = ("s32 fn_803C4D3C(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n"
      "                s16 *key, s16 mul, s16 add) {\n")
a = SRC.index(H2)
F2 = SRC[a:SRC.index("\n}\n", a) + 3]
D2 = F2.replace("    const s32 *tbl = lbl_80515A00;\n", "").replace("tbl[", "lbl_80515A00[")
DO = ("    s32 s2R;\n    s32 s1R;\n    s32 s1L;\n    s32 i;\n    s32 v1R;\n    s32 dL;\n    s32 dR;\n    s32 s2L;\n"
      "    s16 scaleR;\n    s16 scaleL;\n")
DN = ("    s32 s2L;\n    s32 s2R;\n    s32 s1R;\n    s32 s1L;\n    s32 i;\n    s32 v1R;\n    s32 dL;\n    s32 dR;\n"
      "    s16 scaleL;\n    s16 scaleR;\n")
B = D2.replace(DO, DN)          # wave 62's dir_ord: 45 rows, 188 instructions
assert B != D2
POA = "#pragma opt_propagation off\n"
POB = "#pragma opt_propagation reset\n"
KEY = "        *key = *key * mul + add;\n"
assert B.count(KEY) == 2
DECL_END = "    s16 *hR = histR;\n\n"
NBLK = "    nblk = nsmpl / 2;\n"
LOADS = "    s2R = histR[1];\n"


def addv(f, decl, pos, init):
    """add's loop value in a local `a`: decl goes after the declarations, init at pos."""
    f = f.replace(KEY, KEY.replace("add;", "a;"))
    f = f.replace(DECL_END, DECL_END.replace("\n\n", "\n") + decl + "\n")
    if pos == "top":
        f = f.replace(NBLK, init + NBLK)
    elif pos == "nblk":
        f = f.replace(NBLK, NBLK + init)
    else:
        f = f.replace(LOADS, LOADS + init)
    return f


REPL = {"dir_ord": [(F2, B)], "po_dir": [(F2, POA + B + POB)]}
for pos in ("top", "nblk", "loads"):
    REPL["po_zaddr_" + pos] = [(F2, POA + addv(B, "    int zero = 0;\n    s32 a;\n", pos,
                                                "    (void)&add;\n    a = add + zero;\n") + POB)]
    REPL["po_z_" + pos] = [(F2, POA + addv(B, "    int zero = 0;\n    s32 a;\n", pos, "    a = add + zero;\n") + POB)]
# RESULTS (wave 63):
# po_dir 157 (opt_propagation off alone moves everything: add still v42, every register shifts), po_z*/po_zaddr* 157.
# Round 2: add kept in memory (address taken, no pragma), so each read is a load into a temporary of its own.
REPL["addr_void"] = [(F2, B.replace(NBLK, "    (void)&add;\n" + NBLK))]
REPL["addr_pa"] = [(F2, B.replace(DECL_END, DECL_END.replace("\n\n", "\n") + "    const s16 *pa = &add;\n\n")
                    .replace(KEY, KEY.replace("add;", "*pa;")))]
REPL["addr_a"] = [(F2, addv(B, "    s32 a;\n", "top", "    a = *&add;\n"))]
# RESULTS round 2: addr_void 45, addr_a 45 (`*&add` is add: still v42), addr_pa 8 (!): `const s16 *pa = &add;` with
# both key updates reading *pa.  add is no longer loaded at the entry into its parameter node; the loop's load is
# hoisted by code motion to the end of the entry block as a back-end temporary (v79), numbered after k0/k1's
# extsh, and takes r0 (k1's extsh then r10).  Left: nblk's sum (v74) r18 for r12 (pass 0 puts nblk's srawi after
# the history loads, so v74 meets s2L's load, r12), and the third prediction's dL * scaleL / shift sum swapped
# (colsim: v128 one neighbour fewer among i, s1R, s2R or one coalesced parameter alone, or v132 one more).
P = REPL["addr_pa"][0][1]
HLOADS = "    s1L = histL[0];\n    s2L = histL[1];\n    s1R = histR[0];\n    s2R = histR[1];\n"
assert HLOADS in P
REPL["pa_hload"] = [(F2, P.replace(HLOADS, HLOADS.replace("histL[", "hL[").replace("histR[", "hR[")))]
REPL["pa_loads_first"] = [(F2, P.replace(NBLK + HLOADS, HLOADS + NBLK))]
HDECL = "    s16 *hL = histL;\n    s16 *hR = histR;\n"
assert HDECL in P
REPL["pa_hinit_late"] = [(F2, P.replace(HDECL, "    s16 *hL;\n    s16 *hR;\n")
                          .replace(HLOADS, HLOADS + "    hL = histL;\n    hR = histR;\n"))]
REPL["pa_hinit_mid"] = [(F2, P.replace(HDECL, "    s16 *hL;\n    s16 *hR;\n")
                         .replace(NBLK, NBLK + "    hL = histL;\n    hR = histR;\n"))]
# RESULTS round 3: pa_hload, pa_loads_first, pa_hinit_late, pa_hinit_mid all 8 (the same rows): pass 0 orders
# block 1 by height and opcode class (schedsim), so statement order there moves nothing.  Retail's registers in
# block 1 need, in pass 0: nblk's add (v74), then add's load (r0 forbidden for v74, and v73's srwi r0 must not
# meet add), then nblk's srawi, then s2L's load (v74 and s2L share r12).  The hoisted load is the LAST input of
# block 1 and every load has height 2, so it can never come before the history loads: add's load must be an
# input of its own near the top, while its value keeps a number above k0/k1's extsh.
# Round 4: add read at the top through pa into a local / through a one-line inline.
INL = "static inline s32 adx_rd16(const s16 *p) {\n    return *p;\n}\n\n"
HDR2 = "s32 fn_803C4D3C(s8 *src"
PA = "    const s16 *pa = &add;\n"
for nm, decl, init in (("top_a", "    s32 a;\n", "    a = *pa;\n"),
                       ("top_inl", "    s32 a;\n", "    a = adx_rd16(pa);\n"),
                       ("top_inl_amp", "    s32 a;\n", "    a = adx_rd16(&add);\n")):
    f = P.replace(KEY.replace("add;", "*pa;"), KEY.replace("add;", "a;"))
    if "amp" in nm:
        f = f.replace(PA, "")
    f = f.replace(DECL_END.replace("\n\n", "\n") + PA + "\n", DECL_END.replace("\n\n", "\n") + (PA if "amp" not in nm else "") + decl + "\n")
    f = f.replace(NBLK, init + NBLK)
    REPL[nm] = [(F2, (INL if "inl" in nm else "") + f)]
# RESULTS round 4: top_a 45, top_inl 45: read at the top, `*pa` is folded back into add (the front end propagates
# pa = &add there), so add is the parameter's entry load v42 again; only a read inside the loop stays a load.
# (top_inl_amp: a broken replacement, not built.)  schedsim what-ifs on block 1 (build/t/ss2..ss5.py, the gekko
# model with instructions removed or moved): the hoisted load (last input) can never come before nblk's srawi and
# s2L's load in the needed order; add's load must be an early input (the parameter's own entry load), and then
# nblk's srawi still loses the integer unit to the class-0 MRs (src, dstL, dstR, histL/histR, hL/hR) until after
# s2L's load, unless the history loads go through hL with histL's own MR gone (hload_no3), or s2L is loaded last.
# Round 5: the third prediction (v128 dL * scaleL, v132 its shift sum) written in place.
T3 = "            s1L = dL * scaleL + ((k0 * s2L + k1 * s1L) >> 12);\n"
T4 = "            s1R = dR * scaleR + ((k0 * s2R + k1 * s1R) >> 12);\n"
TL = "            dL = lbl_80515A00[dL & 0xF];\n"
TR = "            dR = lbl_80515A00[dR & 0xF];\n"
assert T3 in P and T4 in P and TL in P and TR in P
IPL = [(TL, "            dL = lbl_80515A00[dL & 0xF] * scaleL;\n"),
       (T3, "            s1L = dL + ((k0 * s2L + k1 * s1L) >> 12);\n")]
IPR = [(TR, "            dR = lbl_80515A00[dR & 0xF] * scaleR;\n"),
       (T4, "            s1R = dR + ((k0 * s2R + k1 * s1R) >> 12);\n")]
def rp(f, pairs):
    for a_, b_ in pairs:
        assert a_ in f, a_
        f = f.replace(a_, b_)
    return f
REPL["ip_dL"] = [(F2, rp(P, IPL))]
REPL["ip_dR"] = [(F2, rp(P, IPR))]
REPL["ip_both"] = [(F2, rp(P, IPL + IPR))]
REPL["sh_v1R"] = [(F2, rp(P, [(T3, "            v1R = (k0 * s2L + k1 * s1L) >> 12;\n"
                                   "            s1L = dL * scaleL + v1R;\n")]))]
REPL["sh_s1L"] = [(F2, rp(P, [(T3, "            s1L = (k0 * s2L + k1 * s1L) >> 12;\n"
                                   "            s1L = dL * scaleL + s1L;\n")]))]
REPL["sh_dL"] = [(F2, rp(P, [(T3, "            dL = dL * scaleL;\n"
                                  "            s1L = dL + ((k0 * s2L + k1 * s1L) >> 12);\n")]))]
# RESULTS round 5: ip_dL 96, ip_dR 170, ip_both 169 (in place, the products move); sh_v1R / sh_s1L / sh_dL 8 (the
# front end rebuilds the same expression).  B25 (the third prediction) is scheduled again in pass 1 (its dead
# extsh/rlwinm are deleted by the allocator), so retail's pass-0 order may differ from its final one: colsim on
# addr_pa with the dR table load placed between the product and the shift (edge v128-v59 gone, v132-v59 new) leaves
# only v128 wrong.  Round 6: the dR table read written after s1L's sum (still before its clamp, so still in B25).
S3 = TR + "            s1L = dL * scaleL + ((k0 * s2L + k1 * s1L) >> 12);\n"
assert (TL + S3) in P
REPL["dR_after"] = [(F2, P.replace(TL + S3, TL + T3 + TR))]
REPL["dR_before_dL"] = [(F2, P.replace(TL + S3, TR + TL + T3))]
# RESULTS round 6: dR_before_dL 8 (same rows), dR_after 170.  colsim on addr_pa: with the product (v128) defined
# before the shift (v132) in pass 0, every neighbour of v132 is one of v128's (v128 is live from its mullw to the
# add, v132 only from the srawi), so v128 always has one more (29 vs 28) and is pushed in a later pass, coloured
# first; schedsim: the dL table load is urgent at cycle 1 (it frees the product), so no input order of block 25
# puts the srawi first.  Only a structural change fixes it (one coalesced pair fewer, or a v132-only neighbour).
# Round 7 (after C3 matched fn_803C4ADC, merged in wt38/int): C3's matching form ported to this function, the
# same entry and block-end levers (zero, inL/keepL, inR/keepR, hL/hR, both pragmas) with this function's loop.
C3P_HEAD = """#pragma opt_propagation off
#pragma opt_dead_assignments off
s32 fn_803C4D3C(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,
                s16 *key, s16 mul, s16 add) {
    int zero = 0;
    s32 s2L;
    s32 s2R;
    s32 s1R;
    s32 j;
    s32 nblk;
    s32 s1L;
    s32 i;
    s32 dL;
    s32 dR;
    s16 scaleL;
    s16 scaleR;
    s32 v1R;
    s16 *hL;
    s16 *inR;
    s16 *keepR;
    s16 *inL;
    s16 *keepL;
    s16 *hR;

    nblk = nsmpl / 2;
    inL = (s16 *)((u8 *)histL - zero);
    keepL = inL;
    inR = (s16 *)((u8 *)histR - zero);
    keepR = inR;
    hL = histL;
    hR = histR;
    s1L = inL[0];
    s2L = inL[1];
    s1R = inR[0];
    s2R = inR[1];
    for (i = 0; i < nblk; i++) {
        if (*(s16 *)src & 0x8000) {
            return i * 2;
        }
        scaleL = (s16)(((*(s16 *)src ^ *key) & 0x1FFF) + 1);
        *key = *key * mul + add;
        *key &= 0x7FFF;
        if (*(s16 *)(src + 0x12) & 0x8000) {
            return i * 2;
        }
        scaleR = (s16)(((*(s16 *)(src + 0x12) ^ *key) & 0x1FFF) + 1);
        *key = *key * mul + add;
        *key &= 0x7FFF;
        src += 2;
        for (j = 0; j < 16; j++) {
            dL = src[0];
            dR = src[0x12];
            src++;
            s2L = (dL >> 4) * scaleL + ((k0 * s1L + k1 * s2L) >> 12);
            CLIP16(s2L);
            v1R = (dR >> 4) * scaleR + ((k0 * s1R + k1 * s2R) >> 12);
            CLIP16(v1R);
            s2R = v1R;
            v1R = (s2L + v1R) * 7 / 10;
            CLIP16(v1R);
            dstR[0] = v1R;
            dstL[0] = v1R;
            dL = lbl_80515A00[dL & 0xF];
            dR = lbl_80515A00[dR & 0xF];
"""
C3P_T3 = """            s1L = dL * scaleL + ((k0 * s2L + k1 * s1L) >> 12);
            CLIP16(s1L);
            s1R = dR * scaleR + ((k0 * s2R + k1 * s1R) >> 12);
            CLIP16(s1R);
"""
C3P_TAIL = """            v1R = (s1L + s1R) * 7 / 10;
            CLIP16(v1R);
            dstR[1] = v1R;
            dstL[1] = v1R;
            dstL += 2;
            dstR += 2;
        }
        keepL = (s16 *)((u8 *)keepL + zero);
        hL = (s16 *)((u8 *)hL + zero);
        keepR = (s16 *)((u8 *)keepR + zero);
        hR = (s16 *)((u8 *)hR + zero);
        src += 0x12;
    }
    hL[0] = s1L;
    hL[1] = s2L;
    hR[0] = s1R;
    hR[1] = s2R;
    return nsmpl;
}
#pragma opt_dead_assignments reset
#pragma opt_propagation reset
"""
C3P = C3P_HEAD + C3P_T3 + C3P_TAIL
REPL["c3p"] = [(F2, C3P)]
# the k1 product of the fourth prediction into dead dL, as C3's
REPL["c3p_k1dL"] = [(F2, C3P.replace("((k0 * s2R + k1 * s1R) >> 12)", "((k0 * s2R + (dL = k1 * s1R)) >> 12)"))]
# the third prediction's dL * scaleL product into v1R (dead between the first stores and the second mix)
REPL["c3p_pv1R"] = [(F2, C3P.replace("s1L = dL * scaleL + (", "s1L = (v1R = dL * scaleL) + ("))]
# RESULTS round 7: c3p 96 rows (187 instructions: under the pragmas s2R and v1R coalesce into r10, the mr goes),
# c3p_k1dL 96, c3p_pv1R 96.  autowant + colsim on c3p (build/t/cs18.py): 25 wrong; with add given one more
# neighbour (or renumbered after k0/k1's extsh) the same two misses as addr_pa remain: nblk's sum (r18 for r12)
# and the third prediction's product/shift pair.  So C3's form does not by itself reach the two leftovers here.
# Round 8: addr_pa without wave 59's block-end copies (histL/histR live through the loop as parameters).
CPY = ("        histL = hL;\n        histR = hR;\n")
assert CPY in P
_P0 = P[:P.index("        /* Not the original's code: histL/histR never change")] + P[P.index(CPY) + len(CPY):]
_P0 = _P0.replace(HDECL, "")
REPL["pa_nohist"] = [(F2, _P0)]
REPL["pa_noL"] = [(F2, P.replace(CPY, "        histR = hR;\n"))]
REPL["pa_noR"] = [(F2, P.replace(CPY, "        histL = hL;\n"))]
# RESULTS round 8: pa_nohist 197 (187 instructions), pa_noL 172, pa_noR 172: wave 59's block-end copies are still
# needed with add in r0 (colsim, build/t/cs19.py: hL or hR coloured instead of coalesced takes r0, not r6/r8).
#
# WAVE 63 (C9) SUMMARY.  Best lead: addr_pa, 8 rows, 188 instructions (src keeps its 39-row form: addr_pa's
# `const s16 *pa = &add;` is contrived and does not match).  autowant on addr_pa: only v128/v132 differ (plus the
# entry's nblk sum v74, r18 for r12, whose rows autowant does not align).
# (1) The third prediction (block 25): retail colours the shift (v132, r20) before the product dL * scaleL (v128,
#     r27).  Our product is coloured first because it is pushed in a later simplify pass (degree 29 vs 28).  Pass
#     0 always issues the product's mullw before the srawi (the dL table load is urgent at cycle 1 and frees the
#     product; schedsim over every input order with up to two moves, build/t/b25.py/b25b.py), so every value live
#     during the shift is live during the product, and the product also meets the sum (v131): its degree is always
#     the shift's plus one.  Dead instructions (the unfused `& 0xF`, the store's extsh) do not extend lifetimes (the
#     trace's edges match a model that ignores them).  colsim (cs14/cs17/cs20): no renumbering of v128..v132, v59
#     or v60, and no spill-cost change, fixes it.  It IS fixed by one fewer neighbour for the product (a coalesced
#     parameter pair counted once, i, s1R or s2R) or one more for the shift alone (a physical register, or the sum
#     living past the srawi): no source form found for either.  Removing a coalesced pair everywhere (cs16) breaks
#     every register.  The same pair is wrong in dir_ord (v127/v131) and in C3's ported form (c3p: v133/v137).
# (2) The entry (block 1): nblk's sum needs add's load before nblk's srawi and s2L's load after it (pass 0).
#     With pa the load is hoisted to the end of block 1's input (always after the history loads).  In C3's form
#     (c3p, add a parameter load before the history loads) schedsim (build/t/ss6.py) puts the srawi one slot late:
#     it is ready at cycle 4 and loses the integer slot to the LIS of the table address (frees), then to the MRs of
#     src, dstL and dstR (opcode class 0 before 2), so it issues in s2L's load cycle; one integer instruction fewer
#     in block 1 (or one more load before s2L's) would put it first.  c3p also needs add one more neighbour.
