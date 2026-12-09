"""Wave 63 (C3): fn_803C4ADC only.  Wave 62's GOAL levers, not tried on this function before:
G2's `+ zero` under `#pragma opt_propagation off` (a back-end temporary numbered where its
statement is generated), C6's array elements numbered by first use, const pointer parameters,
values written in place, a discarded read.  Aim: one neighbour fewer for the hoisted table
address (direct-index form), or nodes of k0's/k1's own coalesced into r9/r10."""
import os
SCORE = ["fn_803C4ADC"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = open(os.path.join(_root, "src", "CRI", "adx_adpcm.c"), encoding="utf-8").read().replace("\r\n", "\n")
H1 = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
a = SRC.index(H1)
F1 = SRC[a:SRC.index("\n}\n", a) + 3]
D = F1.replace("    const s32 *tbl;\n", "").replace("    tbl = lbl_80515A00;\n", "").replace("tbl[", "lbl_80515A00[")
DECL = ("    const s32 *tbl;\n    s32 s2R;\n    s32 s1R;\n    s32 j;\n    s32 nblk;\n    s32 s1L;\n    s32 i;\n"
        "    s32 dL;\n    s32 dR;\n    s32 s2L;\n    s16 scaleR;\n    s16 scaleL;\n    s32 v1R;\n")
assert DECL in F1
# wave 61/62's colsim-wanted declaration order for the direct form: s2L first, scaleL before scaleR
DD = DECL.replace("    const s32 *tbl;\n", "")
DO1 = "    s32 s2L;\n" + DD.replace("    s32 s2L;\n", "").replace("    s16 scaleR;\n    s16 scaleL;\n", "    s16 scaleL;\n    s16 scaleR;\n")
D1 = D.replace(DD, DO1)
POA = "#pragma opt_propagation off\n"
POB = "#pragma opt_propagation reset\n"
REPL = {"cur": [(F1, F1)], "direct": [(F1, D)], "direct_o1": [(F1, D1)]}
# Round 1: the declared form under opt_propagation off (tbl kept as a variable = a declared local's index).
REPL["po_cur"] = [(F1, POA + F1 + POB)]
REPL["po_direct"] = [(F1, POA + D + POB)]
REPL["po_direct_o1"] = [(F1, POA + D1 + POB)]
# RESULTS (round 1): cur 25, direct 31, direct_o1 98, po_cur 94, po_direct 96, po_direct_o1 90 (all 152 instructions;
# under opt_propagation off the declared pointer's address is still a back-end temporary, v78 after the locals).
# Round 2: G2's `+ zero` (opt_propagation off) as the second definition of a history pointer.  A pass tracer
# (build/t/ptrace.py: alloctrace's Tracer with breakpoints on every pass entry that starts with push ebx) shows the
# back end runs copy and add propagation again AFTER constant propagation, so the folded add must leave a
# self-copy that survives to the allocator for the pointer to keep two definitions.
RESTORE = "        histL = hL;\n        histR = hR;\n"
FIN = "    histL[0] = s1L;\n    histL[1] = s2L;\n    histR[0] = s1R;\n    histR[1] = s2R;\n"
FINH = FIN.replace("histL", "hL").replace("histR", "hR")
HLR = "    s16 *hL = histL;\n    s16 *hR = histR;\n"
ZD = "    s32 zero = 0;\n"
def zdecl(f, first=True):
    h = f.index("{\n") + 2
    return f[:h] + ZD + f[h:] if first else f.replace(HLR, HLR + ZD)
assert RESTORE in D and FIN in D and HLR in D
REPL["z_hl"] = [(F1, POA + zdecl(D.replace(RESTORE, "        hL += zero;\n        hR += zero;\n").replace(FIN, FINH)) + POB)]
REPL["z_hist"] = [(F1, POA + zdecl(D.replace(HLR, "").replace(RESTORE, "        histL += zero;\n        histR += zero;\n")) + POB)]
ENT = "    nblk = nsmpl / 2;\n"
REPL["z_b"] = [(F1, POA + zdecl(D.replace(RESTORE, "        hL += zero;\n        hR += zero;\n").replace(FIN, FINH)
                                 .replace(HLR, "    s16 *hL;\n    s16 *hR;\n")
                                 .replace(ENT, ENT + "    histL += zero;\n    histR += zero;\n    hL = histL;\n    hR = histR;\n")) + POB)]
# RESULTS (round 2): z_hl 104, z_hist 61, z_b 156, all 156-157 instructions: with an s32 (= long) zero the back end's
# constant propagation does not fold the add (ptrace: LI/RLWINM/ADD reach the scheduler).  Round 2b: an int zero.
ZI = "    int zero = 0;\n"
for k in ("z_hl", "z_hist", "z_b"):
    REPL[k + "_i"] = [(o, n.replace(ZD, ZI)) for o, n in REPL[k]]
# RESULTS (round 2b): the same 104/61/156: ptrace shows constant propagation changes nothing (183 -> 183 pcode); the
# zero reaches the pointer add through `zero << 1` (RLWINM), which it does not fold.  Round 2c: the zero added to
# the byte address, no shift.
def byteadd(s, p):
    return s.replace("        %s += zero;\n" % p, "        %s = (s16 *)((u8 *)%s + zero);\n" % (p, p)).replace(
        "    %s += zero;\n" % p, "    %s = (s16 *)((u8 *)%s + zero);\n" % (p, p))
for k in ("z_hl", "z_hist", "z_b"):
    REPL[k + "_ib"] = [(o, byteadd(byteadd(byteadd(byteadd(n, "hL"), "hR"), "histL"), "histR")) for o, n in REPL[k + "_i"]]
# RESULTS (round 2c): z_hl_ib 55, z_b_ib 55, z_hist_ib 115, all 152 instructions: the byte-address zero is folded.
# z_b_ib's trace: ONE node per history pointer (MR v35 = r6 at the entry, live to the final stores: the copy the
# fold leaves after the first copy propagation is not propagated again), hL/hR gone.  But under the pragma the
# scales' raw loads take the declared indices (their extsh'd values become later lifetimes) and add is pushed early
# (r23): colsim 27 wrong, greedy renumbering 15.  Round 3: the pragma form rebuilt toward (c): the raw scale loads
# as common subexpressions (two reads of *(s16 *)src, as the front end's CSE numbers them without the pragma), one
# history node per pointer from an entry zero add, and k0/k1 given nodes by an entry zero add of their own.
SCL = ("        scaleL = *(s16 *)src;\n        if (scaleL & 0x8000) {\n            return i * 2;\n        }\n"
       "        scaleL = (s16)(((scaleL ^ *key) & 0x1FFF) + 1);\n")
SCR = ("        scaleR = *(s16 *)(src + 0x12);\n        if (scaleR & 0x8000) {\n            return i * 2;\n        }\n"
       "        scaleR = (s16)(((scaleR ^ *key) & 0x1FFF) + 1);\n")
SCLc = ("        if (*(s16 *)src & 0x8000) {\n            return i * 2;\n        }\n"
        "        scaleL = (s16)(((*(s16 *)src ^ *key) & 0x1FFF) + 1);\n")
SCRc = ("        if (*(s16 *)(src + 0x12) & 0x8000) {\n            return i * 2;\n        }\n"
        "        scaleR = (s16)(((*(s16 *)(src + 0x12) ^ *key) & 0x1FFF) + 1);\n")
assert SCL in D and SCR in D
def cse(f):
    return f.replace(SCL, SCLc).replace(SCR, SCRc)
BZ = lambda p: "    %s = (s16 *)((u8 *)%s + zero);\n" % (p, p)
PA = zdecl(cse(D).replace(HLR, "").replace(RESTORE, "").replace(ENT, ENT + BZ("histL") + BZ("histR"))).replace(ZD, ZI)
REPL["P_a"] = [(F1, POA + PA + POB)]
REPL["P_b"] = [(F1, POA + PA.replace(ENT, ENT + "    k0 += zero;\n    k1 += zero;\n") + POB)]
REPL["P_c"] = [(F1, POA + PA.replace(ENT, "    k0 += zero;\n    k1 += zero;\n" + ENT) + POB)]
REPL["P_cse"] = [(F1, POA + cse(D) + POB)]
# RESULTS (round 3): P_cse 31, byte-identical to `direct` (the pragma changes nothing once the raw scale loads are
# common subexpressions); P_a/P_b/P_c 186 (a stmw r18: with hL/hR gone and the entry zero add alone, histL/histR are
# read straight again: the first copy propagation folds the param copy into the add before constprop).  ptrace of
# z_b_ib: constprop turns `ADD r35 = r6, zero` into `MR r35 = r6`, which no later copy propagation removes (one
# node per pointer); the loop's `hL += zero` becomes `MR r44 = r44`, deleted by the copy propagation after value
# numbering 2, which then propagates `hL = histL` too.  With s16 k0 the entry zero add is narrowed (EXTSH k0 = ADD),
# so after the fold k0's node is the extsh'd value again (P_b).
# Round 4 (wave 62's (b)): histL's entry web kept by the zero add (MR r35 = r6 after constprop, not propagated),
# hL = histL copied at the entry and the final stores through hL, and a DEAD store to histL in the loop
# (opt_dead_assignments off) so the copy hL = histL is not available at the final stores: hL keeps its node live
# everywhere, histL's ends in the entry; the allocator deletes the dead store when it builds the graph.
PDA = "#pragma opt_dead_assignments off\n"
PDB = "#pragma opt_dead_assignments reset\n"
def qb(dead, at="end"):
    f = cse(D).replace(HLR, "    s16 *hL;\n    s16 *hR;\n").replace(FIN, FINH)
    f = f.replace(ENT, ENT + BZ("histL") + BZ("histR") + "    hL = histL;\n    hR = histR;\n")
    if at == "end":
        f = f.replace(RESTORE, dead)
    else:
        f = f.replace(RESTORE, "").replace("        if (*(s16 *)src & 0x8000) {\n", dead + "        if (*(s16 *)src & 0x8000) {\n", 1)
    return POA + PDA + zdecl(f).replace(ZD, ZI) + PDB + POB
REPL["Q_b0"] = [(F1, qb("        histL = 0;\n        histR = 0;\n"))]
REPL["Q_b1"] = [(F1, qb("        histL++;\n        histR++;\n"))]
REPL["Q_b2"] = [(F1, qb("        histL = 0;\n        histR = 0;\n", "top"))]
# RESULTS (round 4): Q_b0/Q_b1/Q_b2 186: the dead store is a web of its own (LI r61 = 0, a later lifetime), so it
# does not kill the copy hL = histL, which the first copy propagation folds; histL is read straight again.
# What ptrace shows instead: a copy survives the LAST copy propagation (the one after value numbering 2) only if
# one of its uses is then still a move (all or nothing), so z_b_ib's `MR r35 = r6` (constprop's fold of the entry
# zero add) lives because its use `hL = histL` was still a move in that pass; hL itself (a self-move in the loop
# until then) is propagated in it.  Round 5: (c)'s base (z_b_ib with the raw scale loads as CSEs) and (b) as a
# three-link chain: histL (zero add: MR r6) -> hE (entry loads; its use hL = hE is a move in the last pass) -> hL
# (loop self-move, final stores, propagated into hE in the last pass): histL's node ends at hE's copy in the entry,
# hE's lives everywhere.
def qc(chain):
    f = cse(D).replace(RESTORE, "        hL = (s16 *)((u8 *)hL + zero);\n        hR = (s16 *)((u8 *)hR + zero);\n").replace(FIN, FINH)
    if chain:
        f = f.replace(HLR, "    s16 *hE;\n    s16 *hER;\n    s16 *hL;\n    s16 *hR;\n")
        f = f.replace(ENT, ENT + BZ("histL") + BZ("histR") + "    hE = histL;\n    hER = histR;\n    hL = hE;\n    hR = hER;\n")
        f = f.replace("= histL[", "= hE[").replace("= histR[", "= hER[")
    else:
        f = f.replace(HLR, "    s16 *hL;\n    s16 *hR;\n").replace(ENT, ENT + BZ("histL") + BZ("histR") + "    hL = histL;\n    hR = histR;\n")
    return POA + zdecl(f).replace(ZD, ZI) + POB
REPL["Q_c0"] = [(F1, qc(False))]
REPL["Q_e"] = [(F1, qc(True))]
# RESULTS (round 5): Q_c0 172 and Q_e 172 (151 instructions: v1R and s2R coloured alike, the copy goes).  The alias
# pass (config 0x5BE0E0, before the first copy propagation) collapses the copy chain of Q_e, so both builds have ONE
# history node per pointer live everywhere (MR v35 = r6).  colsim on Q_c0's graph (build/t/r4.py): two entry-only
# phantoms coalesced into r9/r10 ending at k0's/k1's extsh + s2L declared first + scaleL before scaleR + the fourth
# prediction's products swapped = 0 wrong (all 64 aligned nodes); without the swap 2; one phantom alone 30.
# So wave 62's (c) holds on a graph that now BUILDS.  Round 6: nodes for k0/k1.  The param's own web keeps
# `MR r38 = r9` while one of its uses is a move: an s16 copy kk0 = k0 whose only other use is its own zero add in the
# loop (a self-move after constprop until the last copy propagation deletes it, as z_b_ib's hL).
def kq(f, form):
    g = f.replace("    int zero = 0;\n", "    int zero = 0;\n", 1)
    g = g.replace("    s16 *hL;\n    s16 *hR;\n", "    s16 *hL;\n    s16 *hR;\n    s16 kk0;\n    s16 kk1;\n")
    g = g.replace("    hL = histL;\n    hR = histR;\n", "    hL = histL;\n    hR = histR;\n    kk0 = k0;\n    kk1 = k1;\n")
    g = g.replace("        hL = (s16 *)((u8 *)hL + zero);\n", "        hL = (s16 *)((u8 *)hL + zero);\n" + form)
    return g
QC0 = qc(False)
REPL["R1"] = [(F1, kq(QC0, "        kk0 = kk0 + zero;\n        kk1 = kk1 + zero;\n"))]
REPL["R2"] = [(F1, kq(QC0, "        kk0 = kk0;\n        kk1 = kk1;\n"))]
# RESULTS (round 6): R1/R2 172 (151 instructions): the front end deletes the dummy kk0/kk1 (no observable use), so
# k0/k1 stay read straight.  ptrace findings: the alias pass (0x5BE0E0) collapses vreg-to-vreg copies whose
# destination has one reaching definition (even into a move) and deletes self-moves (z_b_ib's hL self-move goes in
# the alias pass before the last copy propagation); copy propagation (0x5D18D0) also propagates a copy from a
# physical register unless one of its uses is a move or reached by two definitions; dead LIs go in 0x5D1B00 (after
# constprop).  colsim on Q_c0 (r5.py/r7.py): ONLY add (v42) needs two more permanent neighbours (two coalesced nodes
# adjacent to add alone, any colour, give 0 wrong with o1 + the swap); one more (e.g. physical r1, were add loaded
# before key/mul in pass 0) plus the address numbered just above add (a lowest declared local) also gives 0.
# Round 7: entry-only copies of the history parameters (coalesced into r6/r8, adjacent to add, not the address):
# hA = histL - zero (constprop: MR hA = r6), loads through hA, and hA's move use tA = hA kept alive to the last copy
# propagation by tA's own loop zero add and tA's observable use folded into hL's loop zero add.
def s1(f, both=True):
    g = f
    ps = (("L", "hA", "tA", "histL", "hL"), ("R", "hAR", "tAR", "histR", "hR")) if both else (("L", "hA", "tA", "histL", "hL"),)
    for s, A, T, H, HL in ps:
        g = g.replace("    s16 *hL;\n", "    s16 *hL;\n    s16 *%s;\n    s16 *%s;\n" % (A, T), 1)
        old = BZ(H)
        assert old in g
        g = g.replace(old, "    %s = (s16 *)((u8 *)%s - zero);\n    %s = %s;\n" % (A, H, T, A) + old, 1)
        g = g.replace("= %s[" % H, "= %s[" % A)
        lo = "        %s = (s16 *)((u8 *)%s + zero);\n" % (HL, HL)
        assert lo in g, lo
        g = g.replace(lo, "        %s = (s16 *)((u8 *)%s + zero);\n        %s = (s16 *)((u8 *)%s + ((s32)%s & zero));\n" % (T, T, HL, HL, T), 1)
    return g
REPL["S1"] = [(F1, s1(QC0))]
REPL["S1L"] = [(F1, s1(QC0, False))]
# RESULTS (round 7): S1 126 (159 instructions), S1L 128 (156): constprop folds x + 0 and x - 0 (SUBF hA = r6, zero
# -> MR hA = r6) but NOT x & 0, so the AND carrying tA's observable use stays (with its add).  Round 7b: tA kept
# without an observable use, under opt_dead_assignments off as well (does the front end keep the self-loop?).
def s2(f):
    g = s1(f, False).replace("        hL = (s16 *)((u8 *)hL + ((s32)tA & zero));\n", "        hL = (s16 *)((u8 *)hL + zero);\n")
    return g.replace(POA, POA + PDA).replace(POB, PDB + POB)
REPL["S2L"] = [(F1, s2(QC0))]
# RESULTS (round 7b): S2L 162 (151 instructions), but ptrace: under opt_dead_assignments off the front end keeps
# tA's self-loop, tA's self-move lives to the alias pass before the last copy propagation, and hA's `MR r45 = r6`
# (its use `tA = hA` still a move in that pass) reaches the allocator: an entry-only coalesced history node.
def s2b(f):
    g = s1(f, True)
    for HL in ("hL", "hR"):
        T = {"hL": "tA", "hR": "tAR"}[HL]
        g = g.replace("        %s = (s16 *)((u8 *)%s + ((s32)%s & zero));\n" % (HL, HL, T), "        %s = (s16 *)((u8 *)%s + zero);\n" % (HL, HL))
    return g.replace(POA, POA + PDA).replace(POB, PDB + POB)
REPL["S2"] = [(F1, s2b(QC0))]
# RESULTS (round 7c): S2 112 rows, 152 instructions (retail's count): both history parameters now have an entry-only
# coalesced node (v45 -> r6, v47 -> r8, adjacent to add, not to the address).  colsim on S2's graph (r11.py): 24
# wrong as built; s2L declared first + scaleL before scaleR leaves 2 (the fourth prediction's two products); with
# those products' numbering swapped: 0 wrong.  Round 8: S2 + the o1 order (s2L right after zero, scaleL before
# scaleR), and the fourth prediction's sum written k1 term first.
def o1z(f):
    g = f.replace("    s32 s2L;\n", "", 1).replace("    int zero = 0;\n", "    int zero = 0;\n    s32 s2L;\n", 1)
    return g.replace("    s16 scaleR;\n    s16 scaleL;\n", "    s16 scaleL;\n    s16 scaleR;\n", 1)
SW4 = ("s1R = dR * scaleR + ((k0 * v1R + k1 * s1R) >> 12);", "s1R = dR * scaleR + ((k1 * s1R + k0 * v1R) >> 12);")
S3 = o1z(s2b(QC0))
REPL["S3"] = [(F1, S3)]
REPL["S3s"] = [(F1, S3.replace(*SW4))]
# RESULTS (round 8): S3 3 rows (152 instructions): only the fourth prediction's products swap colours (ours k0*v1R
# r26, k1*s1R r21).  S3s 3 rows: colours right but the k1 multiply is scheduled first and the add's operands swap
# (the scheduler keeps IR order).  colsim (r12.py): the k1 product at ANY index below the k0 product's gives 0 wrong.
# Round 9: the k1 product assigned inside the sum, k0 term first: into a declared temporary (S4t), or into dL, dead
# after the third prediction (S4d: a new web of dL, numbered with the later lifetimes).
S4t = S3.replace("    s32 v1R;\n", "    s32 v1R;\n    s32 p1R;\n", 1).replace(SW4[0], "s1R = dR * scaleR + ((k0 * v1R + (p1R = k1 * s1R)) >> 12);")
S4d = S3.replace(SW4[0], "s1R = dR * scaleR + ((k0 * v1R + (dL = k1 * s1R)) >> 12);")
REPL["S4t"] = [(F1, S4t)]
REPL["S4d"] = [(F1, S4d)]
# RESULTS (round 9): S4t 0 rows, S4d 0 rows (MATCH, 152 instructions).
# Round 10: strip tests on S4d: T1 without Q_c0's hL/hR (no entry zero add, no hL copy or loop zero add, stores
# through histL/histR); T2 without only the entry zero adds on histL/histR.
def t2(f):
    for H in ("histL", "histR"):
        f = f.replace(BZ(H), "", 1)
    return f
def t1(f):
    f = t2(f)
    for H, HL in (("histL", "hL"), ("histR", "hR")):
        f = f.replace("    s16 *%s;\n" % HL, "", 1).replace("    %s = %s;\n" % (HL, H), "", 1)
        f = f.replace("        %s = (s16 *)((u8 *)%s + zero);\n" % (HL, HL), "", 1)
        f = f.replace("    %s[0] = " % HL, "    %s[0] = " % H).replace("    %s[1] = " % HL, "    %s[1] = " % H)
    return f
REPL["T1"] = [(F1, t1(S4d))]
REPL["T2"] = [(F1, t2(S4d))]
# RESULTS (round 10): T1 115 rows (without hL/hR the history pointers lose their live-everywhere values); T2 0 rows
# (MATCH): the entry zero adds on histL/histR are not needed.  T2 (with S4d's dL, the less contrived of S4t/S4d:
# no extra variable) is in src since wave 63, locals renamed hA/tA/hAR/tAR -> inL/keepL/inR/keepR (declaration
# order kept); ninja OK, fndiff identical (152/152), fn_803C4A78/fn_803C4D3C/fn_803C502C byte-identical to before.
# NOTE: F1 above is fn_803C4ADC's text before wave 63, so these tables no longer apply to the current src.
