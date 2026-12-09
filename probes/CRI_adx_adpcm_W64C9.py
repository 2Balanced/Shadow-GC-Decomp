"""Wave 64 (C9): fn_803C4D3C from wave 62's direct form (W62C3b/W63C9 dir_ord: s2L declared first, scaleL
right after dR, the table indexed straight from lbl_80515A00; add an ordinary parameter).

What-ifs first (build/t/pipe.py: block 1's pass-0 INPUT edited, rescheduled with schedsim's gekko model,
spillsim's IR rebuilt in that order and allocated; build/t/se2..se5.py: block 1 alone):
- The entry needs, in pass 0, add's and key's loads before nblk's srawi and s2L's load after it; with
  the history loads in source order (s1L, s2L, s1R, s2R) that happens only when add's load is input
  before s1L's (so the hoisted load of addr_pa can never do it) AND the class-0 MRs left at cycle 4
  are few enough.  dir_ord's block 1 has nine MRs; its hL/hR copies are plain MRs (height 1) that
  win the second issue slot over the srawi until after s2L's load.
- dir_ord + an MR of k0 (or k1) of its own (MR vK <- r9, the extsh reading vK, coalesced into r9 and
  ending at the extsh) + the history loads read through hL/hR (the copies live through the function,
  so their MRs feed the loads and issue at cycles 0-2): spillsim gives every register but the third
  prediction's product/shift pair (2 wrong; addr_pa has 3).  The k0 node alone (loads through histL)
  gives addr_pa's 3; the loads through hL alone 24; one node per pointer (no hL/hR) 24.
So this round looks for source forms of the two IR shapes: an MR of k0 (or k1) from its argument
register read by the extsh, and history loads through hL/hR."""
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
HLOADS = "    s1L = histL[0];\n    s2L = histL[1];\n    s1R = histR[0];\n    s2R = histR[1];\n"
HVIA = HLOADS.replace("histL[", "hL[").replace("histR[", "hR[")
FINAL = "    histL[0] = s1L;\n    histL[1] = s2L;\n    histR[0] = s1R;\n    histR[1] = s2R;\n    return nsmpl;\n"
HDECL = "    s16 *hL = histL;\n    s16 *hR = histR;\n"
NBLK = "    nblk = nsmpl / 2;\n"
assert HLOADS in B and FINAL in B and HDECL in B and NBLK in B
PDA = "#pragma opt_dead_assignments off\n"
PDR = "#pragma opt_dead_assignments reset\n"
POA = "#pragma opt_propagation off\n"
POR = "#pragma opt_propagation reset\n"


def rp(f, pairs):
    for x, y in pairs:
        assert x in f, x
        f = f.replace(x, y)
    return f


REPL = {}
# Round 1: the two IR shapes, alone and together.
K0D = [(FINAL, FINAL.replace("    return nsmpl;\n", "    k0 = 0;\n    return nsmpl;\n"))]
K1D = [(FINAL, FINAL.replace("    return nsmpl;\n", "    k1 = 0;\n    return nsmpl;\n"))]
HBACK = [(HDECL + "\n" + NBLK, HDECL + "\n    histL = hL;\n    histR = hR;\n" + NBLK), (HLOADS, HVIA)]
REPL["k0dead"] = [(F2, PDA + rp(B, K0D) + PDR)]
REPL["k1dead"] = [(F2, PDA + rp(B, K1D) + PDR)]
REPL["hback"] = [(F2, rp(B, HBACK))]
REPL["hvia"] = [(F2, rp(B, [(HLOADS, HVIA)]))]
REPL["k0dead_hback"] = [(F2, PDA + rp(B, K0D + HBACK) + PDR)]
ZDECL = HDECL.replace("histL;", "(s16 *)((u8 *)histL + zero);").replace("histR;", "(s16 *)((u8 *)histR + zero);")
HPO = [(HDECL, "    int zero = 0;\n" + ZDECL), (HLOADS, HVIA)]
REPL["hpo"] = [(F2, POA + rp(B, HPO) + POR)]
REPL["k0dead_hpo"] = [(F2, POA + PDA + rp(B, K0D + HPO) + PDR + POR)]
REPL["pda"] = [(F2, PDA + B + PDR)]
# RESULTS round 1: k0dead 157, k1dead 157, k0dead_hback 157 (opt_dead_assignments off alone: pda 157; the dead
# `k0 = 0` gives k0 no MR: the extsh still reads r9), hback 45, hvia 45 (the front end's copy propagation turns
# hL[...] back into histL[...]: the loads read histL's own variable), hpo 159, k0dead_hpo 159.
# Round 2: what gives k0 an MR of its own (IR shapes only, read with build/t/se.py).
TOPK = NBLK
REPL["k0z"] = [(F2, POA + rp(B, [(HDECL, HDECL + "    int zero = 0;\n"), (NBLK, "    k0 = k0 + zero;\n" + NBLK)]) + POR)]
REPL["k0n"] = [(F2, rp(B, [(NBLK, "    k0 = (s16)k0;\n" + NBLK)]))]
PROTO = ("s32 fn_803C4D3C(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n"
         "                s16 *key, s16 mul, s16 add);\n")
H2I = H2.replace("s16 k0, s16 k1", "s32 k0, s32 k1")
REPL["k0i"] = [(F2, rp(B, [(H2, H2I), (NBLK, "    k0 = (s16)k0;\n    k1 = (s16)k1;\n" + NBLK)])),
               (PROTO, PROTO.replace("s16 k0, s16 k1", "s32 k0, s32 k1"))]
# RESULTS round 2: k0z 43 (k0 its own extsh at the statement: v38, the loop reads it; history loads go through
# hL/hR here), k0n 169, k0i 47 (s32 parameters with `k0 = (s16)k0;`: the extsh reads r9 at the statement, no mr).
# What-ifs (build/t/p5..p12.py, pipe.py) on dir_ord: an mr of k0 (or k1) from its argument register, read by the
# hoisted extsh, gives every register but nblk's sum and the third prediction's pair (dir_ord alone: 16 wrong); with
# the history loads through hL/hR as well, nblk's sum too.  The third prediction's pair is fixed (0 wrong in all)
# by the shift (or the sum) used by a DEAD instruction in a later block (B26..B28): the allocator's dead-code pass
# keeps the liveness sets computed before it, so the shift stays live past s1L's add (one more neighbour, s1L,
# for the shift alone).  A coalesced copy of the product, shift or sum does not (26-27 wrong).
# Round 3: k0 an s32 parameter read through (s16) in the loop, so it keeps an mr from r9 and the extsh is hoisted.
H2K = H2.replace("s16 k0, s16 k1", "s32 k0, s16 k1")
K0USE = [("(k0 * s1L", "((s16)k0 * s1L"), ("(k0 * s1R", "((s16)k0 * s1R"), ("(k0 * s2L", "((s16)k0 * s2L"),
         ("(k0 * s2R", "((s16)k0 * s2R")]
REPL["k0s32"] = [(F2, rp(B, [(H2, H2K)] + K0USE)), (PROTO, PROTO.replace("s16 k0, s16 k1", "s32 k0, s16 k1"))]
# RESULTS round 3: k0s32 45 (no mr: the s32 parameter used only inside the hoisted (s16) is read straight from r9,
# EXTSH v76 <- r9; same rows as dir_ord, as wave 62 found for s32 k0/k1).
# What-ifs after round 3 (build/t/p13..p18.py): the k0 mr's effect is allocation only (scheduling it and then
# removing it: 16 wrong; inserting it anywhere in block 1 with the schedule unchanged + the dead use: 1).  It is one
# permanent neighbour more for add: a degree-only phantom on add alone gives the same 1 (on everything but add: 16;
# an edge add-r3..r8 changes nothing, those are already add's neighbours through the coalesced parameters).  A copy
# of histL read by the s1L/s2L loads (MR at block 1's start) does the same (1).  addr_pa + the dead use of the shift
# or the sum: 1 (nblk's sum only).
# STOPPED here (coordinator, wave 64): C3 matched fn_803C4D3C with the pragma form (fn_803C4ADC's levers, add read
# through pa into a struct local, and two dead loads into `dd`: one after the history loads, one of the sum after
# the third prediction, which is this table's dead-use finding).  No route here is less contrived: every piece
# found (an r9/r10 mr, loads through hL/hR, a dead use after B25) needs a contrived form of its own.
# Compiles this wave: 12 (k0dead, k1dead, hback, hvia, k0dead_hback, hpo, k0dead_hpo, pda, k0z, k0n, k0i, k0s32).
