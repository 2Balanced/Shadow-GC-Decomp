"""cftcnv wave 64 (C5), round a: fn_8040977C on W63C5a's x_ys_end (round 0 spills retail's six,
191 rows).  spillsim (build/t/c5_e.py, c5_f.py) on x_ys_end's IR: a second value M of a loop
invariant W in {ytab, crr, crg, cbb, cbg, zero}, live across both loops, with no inner-loop use
and W = M copied in the row loop (M defined before the loops; W's own definition replaced by the
copy), gives retail's spills, homes, stmw r15 and every loop colour; 6 prologue colours stay
(cpw/skip r12/r10, q, the skip division's srawi/addze, the dst->f10 load) at any numbering of M.
Question: which C form keeps such a copy in the row loop (not hoisted, not propagated)?"""
import os
_h = os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cftcnv_W63C5a.py")
_ns = {"__file__": _h}
exec(open(_h, encoding="utf-8").read(), _ns)
F, XE, tx, MS = _ns["F"], _ns["REPL"]["x_ys_end"][0][1], _ns["tx"], _ns["MS"]
SCORE = ["fn_8040977C"]
LOC = "    Sint32 bw, bh, x, skip, k;\n"
LOOP = "    for (; y < bh; y++) {\n"
TAIL = "        out1 += skip;\n    }\n"
TABS = {"crr": "lbl_805DEFA4", "crg": "lbl_805DF3A4", "cbb": "lbl_805DF7A4", "cbg": "lbl_805DFBA4", "ytab": "lbl_805DFFC0"}
REPL = {"base": [], "xe": [(F, XE)]}
def f1(w, base=XE, decl="Float32 *"):
    s = tx(base, [(LOC, LOC + "    %s%s0;\n" % (decl, w)), (LOOP, "    %s0 = %s;\n" % (w, TABS[w]) + LOOP),
                  ("        %s = %s;\n" % (w, TABS[w]), "        %s = %s0;\n" % (w, w))])
    return s
def f3(w, base=XE, decl="Float32 *"):
    s = tx(base, [(LOC, LOC + "    %s%s0;\n" % (decl, w)), (LOOP, "    %s0 = %s;\n    %s = %s0;\n" % (w, TABS[w], w, w) + LOOP),
                  ("        %s = %s;\n" % (w, TABS[w]), ""), (TAIL, "        out1 += skip;\n        %s = %s0;\n    }\n" % (w, w))])
    return s
REPL["f1_crr"] = [(F, f1("crr"))]
REPL["f3_crr"] = [(F, f3("crr"))]
Z = "    zero = 0;\n"
REPL["f1_zero"] = [(F, tx(XE, [(LOC, LOC + "    Sint32 zero0;\n"), (Z, "    zero0 = 0;\n"), (LOOP, LOOP + "        zero = zero0;\n")]))]
REPL["f3_zero"] = [(F, tx(XE, [(LOC, LOC + "    Sint32 zero0;\n"), (Z, "    zero0 = 0;\n    zero = zero0;\n"), (TAIL, "        out1 += skip;\n        zero = zero0;\n    }\n")]))]
# Results a: xe 191, f1_crr 181 (the row-head copy is hoisted), f3_crr 32 (BEST so far: stmw r15,
# retail's six spills; crr0's addi is generated in the prologue, p moves to r11), f1_zero 184,
# f3_zero 192 (zero0 is a rematerialised li).
# Round b: the table address in the row loop (hoisted with the others into the preheader) and the
# copy both at the row head and at the row tail (two definitions of W in the loop: not hoisted).
def f4(w, base=XE, decl="Float32 *", head=True):
    s = tx(base, [(LOC, LOC + "    %s%s0;\n" % (decl, w)),
                  ("        %s = %s;\n" % (w, TABS[w]), "        %s0 = %s;\n" % (w, TABS[w]) + ("        %s = %s0;\n" % (w, w) if head else "")),
                  (TAIL, "        out1 += skip;\n        %s = %s0;\n    }\n" % (w, w))])
    return s
for _w in TABS:
    REPL["f4_" + _w] = [(F, f4(_w))]
# Results b: f4_crr 186, f4_crg/cbb 194, f4_cbg 193, f4_ytab 191: the row-head copy is the only
# definition reaching the asm, so copy propagation puts crr0 into the asm statements (crr gone).
# Round c: the same under opt_propagation off (round the function); zero's twin as a copy.
PRP = "#pragma optimizewithasm off\nvoid fn_8040977C("
def noprop(s):
    return [(F, s), (PRP, "#pragma opt_propagation off\n" + PRP), ("\n#pragma optimizewithasm reset\n/* SFX's conversion", "\n#pragma opt_propagation reset\n#pragma optimizewithasm reset\n/* SFX's conversion")]
for _w in TABS:
    REPL["f4np_" + _w] = noprop(f4(_w))
REPL["f3np_crr"] = noprop(f3("crr"))
REPL["f3zc"] = [(F, tx(XE, [(LOC, LOC + "    Sint32 zero0;\n"), (Z, Z + "    zero0 = zero;\n"), (TAIL, "        out1 += skip;\n        zero = zero0;\n    }\n")]))]
REPL["f3zc_np"] = noprop(REPL["f3zc"][0][1])
# Results c: f4np_* = f4_* (186..194: opt_propagation off does not stop the copy going into the
# asm), f3np_crr 32 (= f3_crr), f3zc/f3zc_np 192 (zero0 = zero is constant-propagated: the tail
# copy becomes a second `li zero, 0`).
# Round d: f3 with the other tables also before the loop (all five addresses in the entry block),
# and f3 with crr0's statements at other places in the prologue.
TROW = "        crr = lbl_805DEFA4;\n        crg = lbl_805DF3A4;\n        cbb = lbl_805DF7A4;\n        cbg = lbl_805DFBA4;\n        ytab = lbl_805DFFC0;\n"
def f3b(w="crr"):
    s = f3(w)
    rest = "".join(l.replace("        ", "    ", 1) + "\n" for l in TROW.rstrip("\n").split("\n") if not l.strip().startswith(w + " ="))
    rowrest = "".join(l + "\n" for l in TROW.rstrip("\n").split("\n") if not l.strip().startswith(w + " ="))
    s = tx(s, [(rowrest, ""), (LOOP, rest + LOOP)])
    return s
REPL["f3b_crr"] = [(F, f3b("crr"))]
def f3at(w, at):
    s = tx(XE, [(LOC, LOC + "    Float32 *%s0;\n" % w), (at, at + "    %s0 = %s;\n    %s = %s0;\n" % (w, TABS[w], w, w)),
                ("        %s = %s;\n" % (w, TABS[w]), ""), (TAIL, "        out1 += skip;\n        %s = %s0;\n    }\n" % (w, w))])
    return s
REPL["f3_crr_top"] = [(F, f3at("crr", "    alpha = 255.0f;\n"))]
REPL["f3_crr_y"] = [(F, f3at("crr", "    y = 0;\n"))]
REPL["f3_ytab"] = [(F, f3("ytab"))]
REPL["f3_cbg"] = [(F, f3("cbg"))]
# Results d: f3b_crr 40, f3_crr_top 35 (324), f3_crr_y 32 (= f3_crr), f3_ytab 32 but INVALID
# (ytab0 used first in the prologue moves ytab to the front of the pooled .bss block: the tables'
# offsets change), f3_cbg 60.  In f3 crr0's addi is generated in the entry block (scheduled early,
# p moves to r11); retail computes crr's addi from the preheader's reload with the other tables.
# Round e: crr0 set in the row loop (hoisted to the preheader with the other tables) and two copies
# reaching the asm: one at the row head, one at the end of the inner loop body (crr has two
# definitions in both loops: neither is hoisted, and copy propagation needs one).  spillsim
# (build/t/c5_g.py): 6 (the prologue six only).
IE2 = "                addi pv1, pv1, 0x2\n            }\n        }\n"
def f5(w, inner=IE2, tail=None):
    s = tx(XE, [(LOC, LOC + "    Float32 *%s0;\n" % w),
                ("        %s = %s;\n" % (w, TABS[w]), "        %s0 = %s;\n        %s = %s0;\n" % (w, TABS[w], w, w))])
    if inner:
        s = tx(s, [(inner, "                addi pv1, pv1, 0x2\n            }\n            %s = %s0;\n        }\n" % (w, w))])
    return s
REPL["f5_crr"] = [(F, f5("crr"))]
REPL["f5_crg"] = [(F, f5("crg"))]
# Results e: f5_crr 28, f5_crg 28 (BEST: retail's spills, homes, stmw r15 and every loop register;
# left: the prologue).  spillsim (build/t/c5_h.py, c5_i.py) on f5_crr: cpw r12/skip r10 swap is
# the declaration order (skip numbered below cpw, cpw below ypw); the skip division's srawi/addze
# r4 (retail r0) and the dst->f10 load r0 (retail r4) need the load numbered below the srawi AND
# the srawi scheduled before the load; q r0 (retail r6) is the GQR block's order.
# Round f: f5 with the declarations `Sint32 bw, bh, x, k, kk, kd; Float32 *crr0; Uint32 ypw, cpw;
# Sint32 skip; Uint32 *p;` (spillsim: 4 left).
DECL5 = "    Sint32 bw, bh, x, skip, k;\n    Float32 *crr0;\n    Sint32 kk, kd;\n    Uint32 ypw, cpw;\n    Uint32 *p;\n"
DECL6 = "    Sint32 bw, bh, x, k, kk, kd;\n    Float32 *crr0;\n    Uint32 ypw, cpw;\n    Sint32 skip;\n    Uint32 *p;\n"
F5 = f5("crr")
REPL["f6"] = [(F, tx(F5, [(DECL5, DECL6)]))]
# Results f: f6 22 (cpw/skip right; left: the GQR block (q r0, retail r6, and retail's reload
# between li and oris), the entry block's li/lwz order, the skip division's registers, the
# preheader's table order).  schedsim on f6: every asm instruction is a barrier in pass 0 under
# optimizewithasm off, so retail's `li r6,4; lwz r5,16(r1); oris` (a reload moved above an asm
# instruction) needs the GQR asm compiled with optimizewithasm on (wave 63 C8: then the GQR save is
# retail's).
# Round g: the pragma switched inside the function (is it read per asm statement?).
F6 = REPL["f6"][0][1]
GQR = "    asm {\n        mfspr g, GQR4\n    }\n    lbl_805DEFA0 = g;\n    asm {\n        li q, 4\n        oris q, q, 4\n        mtspr GQR4, q\n    }\n"
def pr(s, pre, mid, at=GQR):
    s = tx(s, [(at, at + mid)]) if mid else s
    return [(F, s), (PRP, pre + PRP)] if pre else [(F, s)]
REPL["g1"] = [(F, tx(F6, [(GQR, GQR + "#pragma optimizewithasm off\n")])), (PRP, "#pragma optimizewithasm on\nvoid fn_8040977C(")]
REPL["g2"] = [(F, tx(F6, [(GQR, "#pragma optimizewithasm on\n" + GQR + "#pragma optimizewithasm off\n")]))]
GQR3 = "    asm {\n        mfspr g, GQR4\n        li q, 4\n        oris q, q, 4\n    }\n    lbl_805DEFA0 = g;\n    asm {\n        mtspr GQR4, q\n    }\n"
REPL["g3"] = [(F, tx(F6, [(GQR, GQR3)]))]
# Results g: g1 22, g2 22 (the pragma is read once per function: switching it inside changes
# nothing), g3 21 (mfspr/li/oris in one asm statement, the C store, then mtspr: q r6 as retail;
# left in the block: retail's reload sits between li and oris, ours after oris - the asm oris is a
# barrier in both passes).
# Round h: the oris (and the li) as C, so the reload and store can be scheduled round it.
GQR4 = "    asm {\n        mfspr g, GQR4\n        li q, 4\n    }\n    lbl_805DEFA0 = g;\n    q |= 0x40000;\n    asm {\n        mtspr GQR4, q\n    }\n"
REPL["g4"] = [(F, tx(F6, [(GQR, GQR4)]))]
GQR5 = "    asm {\n        mfspr g, GQR4\n    }\n    q = 4;\n    lbl_805DEFA0 = g;\n    q |= 0x40000;\n    asm {\n        mtspr GQR4, q\n    }\n"
REPL["g5"] = [(F, tx(F6, [(GQR, GQR5)]))]
GQR6 = "    asm {\n        mfspr g, GQR4\n        li q, 4\n    }\n    q |= 0x40000;\n    lbl_805DEFA0 = g;\n    asm {\n        mtspr GQR4, q\n    }\n"
REPL["g6"] = [(F, tx(F6, [(GQR, GQR6)]))]
# Results h: g4 19, g5 19, g6 19 (the GQR block is retail's in all three; g5 kept: li as C, oris
# as C, the save between them).  Left in the entry block: (1) the allocator needs the skip
# division's srawi before the dst->f10 load in the pass-0 order AND that load numbered below the
# division's temporaries (spillsim, c5_i.py); schedsim's own scheduler re-run on every statement
# order of the entry block (build/t/c5_s.py: 226,800 orders) never gives the srawi first: the
# carry chain bw -> bh -> skip puts the srawi at cycle 12 and the urgent dst->f10 load wins cycle
# 11.  One more instruction on the u, v or ys load (a copy) makes that load urgent at cycle 11 and
# it takes the load slot (c5_s3.py, c5_s4.py: half of all orders, including skip written last,
# which also numbers the dst->f10 load first).  An instruction that is gone from the output: a
# dead copy (dead definitions live until after allocation here, as x_ys_end's multiplies show).
# (2) pass 1: retail's dst->f0C load issues with li r29 right after mtspr: no alias edge from the
# GQR store (ours: store -> load latency 2, the compiler's own edge).
# Round i: g5 with skip written last and a dead copy of u (kd = u, kd is already dead).
G5 = REPL["g5"][0][1]
SKIP = "    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4 * 16;\n"
O1 = "    out1 = p + 8;\n"
UL = "    u = dst->f04;\n"
I0 = tx(G5, [(SKIP, ""), (O1, O1 + SKIP)])
REPL["i0"] = [(F, I0)]
REPL["i1"] = [(F, tx(I0, [(UL, UL + "    kd = (Sint32)u;\n")]))]
REPL["i2"] = [(F, tx(I0, [(UL, UL + "    pu0 = u;\n")]))]
# Results i: i0 20, i1 20 (= i0: a dead COPY is deleted before scheduling, copy propagation drops
# it), i2 20 (the same).  i0: skip's srawi/addze now r0 as retail, the dst->f10 load r5 (retail r4:
# the load is still ahead of the srawi in pass 0).
# Round j: a dead arithmetic use of u (x_ys_end's multiplies survive until after allocation).
REPL["i3"] = [(F, tx(I0, [(UL, UL + "    kd = (Sint32)u + 1;\n")]))]
REPL["i4"] = [(F, tx(I0, [(UL, UL + "    kd = (Sint32)u * 3;\n")]))]
# Results j: i3 20 (= i0: the dead `+ 1` is gone before scheduling), i4 16 (the dead multiply
# survives; dst->f10 load r4 and the skip division r0 as retail; p r6 / subf r5, retail r9 / r4:
# spillsim c5_k.py: p's load must come before bh's srawi in pass 0, then retail's allocation).
# Round k: the preheader's table order.  Retail's B3 builds ytab, crr, cbb, crg, cbg: the order of
# FIRST USE in the inner asm (lfsx ytab, ytab, crr, cbb, crg, cbg), while the .bss pool is crr,
# crg, cbb, cbg, ytab.  Guess: the tables first named in pool order before the loop in locals the
# compiler propagates (the address constants), and the row loop copying them in use order.
I4 = REPL["i4"][0][1]
TROW = "        crr0 = lbl_805DEFA4;\n        crr = crr0;\n        crg = lbl_805DF3A4;\n        cbb = lbl_805DF7A4;\n        cbg = lbl_805DFBA4;\n        ytab = lbl_805DFFC0;\n"
TUSE = "        ytab = tytab;\n        crr0 = tcrr;\n        crr = crr0;\n        cbb = tcbb;\n        crg = tcrg;\n        cbg = tcbg;\n"
TPRO = "    tcrr = lbl_805DEFA4;\n    tcrg = lbl_805DF3A4;\n    tcbb = lbl_805DF7A4;\n    tcbg = lbl_805DFBA4;\n    tytab = lbl_805DFFC0;\n"
TDCL = "    Float32 *tcrr, *tcrg, *tcbb, *tcbg, *tytab;\n"
REPL["k1"] = [(F, tx(I4, [(TROW, TUSE), (LOOP, TPRO + LOOP), ("    Sint32 bw, bh, x, k, kk, kd;\n", TDCL + "    Sint32 bw, bh, x, k, kk, kd;\n")]))]
# Results k: k1 144 (the pool stays crr, crg, cbb, cbg, ytab, but the locals are NOT propagated:
# five live pointers across the loops).
# k2: the five named once in pool order in dead statements (never read), the row loop in retail's
# order.  Dead `x = u + 1` is gone before scheduling (i3), so these may be gone before code too.
TRET = "        ytab = lbl_805DFFC0;\n        crr0 = lbl_805DEFA4;\n        crr = crr0;\n        cbb = lbl_805DF7A4;\n        crg = lbl_805DF3A4;\n        cbg = lbl_805DFBA4;\n"
def k2(s):
    return tx(s, [(TROW, TRET), (LOOP, TPRO + LOOP), ("    Sint32 bw, bh, x, k, kk, kd;\n", TDCL + "    Sint32 bw, bh, x, k, kk, kd;\n")])
REPL["k2"] = [(F, k2(I4))]
# schedsim search on i4's entry block (c5_s7.py, every statement order): with the dead MULTIPLY on
# u no order has both p's load ahead of bh's srawi and skip's srawi ahead of the dst->f10 load
# (the 3-cycle multiply makes u's load urgent at cycle 9, ahead of p's); with a 1-cycle dead use
# (c5_s5.py) the written order (skip last) gives both.  Round l: which 1-cycle dead use survives,
# with k2's table order on top (separate effect, the preheader).
REPL["l1"] = [(F, k2(tx(I0, [(UL, UL + "    kd = (Sint32)u * 4;\n")])))]
REPL["l2"] = [(F, k2(tx(I0, [(UL, UL + "    kd = (Sint32)u << 2;\n")])))]
# Results l: l1 138, l2 138 (INVALID lead: the pool keeps its order, but the row loop's table
# addresses are CSE'd with the dead prologue ones, which then live across both loops).
# Round m: l3 = the 1-cycle dead use alone; l4 = l3 with the prologue names at other offsets (no
# CSE: dead, so possibly gone before code, the question being whether the pool order stays).
L3 = tx(I0, [(UL, UL + "    kd = (Sint32)u * 4;\n")])
REPL["l3"] = [(F, L3)]
TPRO1 = "    tcrr = lbl_805DEFA4 + 1;\n    tcrg = lbl_805DF3A4 + 1;\n    tcbb = lbl_805DF7A4 + 1;\n    tcbg = lbl_805DFBA4 + 1;\n    tytab = lbl_805DFFC0 + 1;\n"
REPL["l4"] = [(F, tx(L3, [(TROW, TRET), (LOOP, TPRO1 + LOOP), ("    Sint32 bw, bh, x, k, kk, kd;\n", TDCL + "    Sint32 bw, bh, x, k, kk, kd;\n")]))]
# Results m: l3 11 (BEST: the dead `kd = (Sint32)u * 4` is a 1-cycle slwi and survives to the
# allocator: retail's whole allocation; left: pass 1's entry-block order (li r29/li r22 before
# the dst->f0C load: the C store's alias edge) and the preheader's table order), l4 138 (invalid:
# `lbl + 1` shares the table address with the loop, CSE'd).
# Round n: n1 = l3 with the GQR save's store as an asm statement through c (c = &lbl_805DEFA0, a
# local declared first: numbered just above bw, as the pool base needs for retail's homes;
# spillsim c5_m.py: retail's allocation; schedsim c5_p3.py/c5_p4.py: retail's pass-1 entry
# block).  n2 = n1 with the tables first named in pool order as dead `&lbl[1]` (no shared
# subexpression) and the row loop in retail's preheader order.
SAVE5 = "    q = 4;\n    lbl_805DEFA0 = g;\n    q |= 0x40000;\n    asm {\n        mtspr GQR4, q\n    }\n"
SAVEA = "    q = 4;\n    q |= 0x40000;\n    asm {\n        stw g, 0(c)\n        mtspr GQR4, q\n    }\n"
ALPHA = "    alpha = 255.0f;\n"
LOC6 = "    Sint32 bw, bh, x, k, kk, kd;\n"
N1 = tx(L3, [(SAVE5, SAVEA), (ALPHA, "    c = &lbl_805DEFA0;\n" + ALPHA), (LOC6, "    Uint32 *c;\n" + LOC6)])
REPL["n1"] = [(F, N1)]
TPRO2 = "    tcrr = &lbl_805DEFA4[1];\n    tcrg = &lbl_805DF3A4[1];\n    tcbb = &lbl_805DF7A4[1];\n    tcbg = &lbl_805DFBA4[1];\n    tytab = &lbl_805DFFC0[1];\n"
REPL["n2"] = [(F, tx(N1, [(TROW, TRET), (LOOP, TPRO2 + LOOP), ("    Uint32 *c;\n", "    Uint32 *c;\n" + TDCL)]))]
# n1/n2 as first written: BUILD FAILED ("c was not assigned to a register (try using register
# qualifier)": an asm operand must be a register variable).  Rewritten: c a register variable
# declared after g2, which numbers it as the local version would (just above bw).
N1 = tx(L3, [(SAVE5, SAVEA), (ALPHA, "    c = &lbl_805DEFA0;\n" + ALPHA),
             ("    register Uint32 g2;\n", "    register Uint32 g2;\n    register Uint32 *c;\n")])
REPL["n1"] = [(F, N1)]
REPL["n2"] = [(F, tx(N1, [(TROW, TRET), (LOOP, TPRO2 + LOOP), (LOC6, TDCL + LOC6)]))]
# Results n: n1 27 (c becomes its own node: `mr r5, r0; addi r7, r5, 0` beside the pool base,
# not the pool base itself, so the save's pool reload is lost), n2 149 (the dead `&lbl[1]` names
# are CSE'd into live pool offsets again).  Compile budget spent here.
# WAVE 64 LEAD: l3, 11 rows (from 165 in src): x_ys_end + f5's crr twin + the declarations of f6 +
# g5's GQR block (li and oris as C round the C store) + skip written last + `kd = (Sint32)u * 4;`
# after u's load (dead; a 1-cycle slwi that lives until after allocation).  Retail's spills, homes,
# stmw r15 and EVERY register (spillsim c5_m.py: retail's allocation).  Left, scheduling only:
#  (a) entry block, pass 1: retail issues the dst->f0C load right after mtspr with li r29, i.e.
#      no alias edge from the GQR store; ours has the compiler's store -> load edge (latency 2), so
#      li r29/li r22 go first.  schedsim (c5_p3.py) with the store as a barrier instead (an asm
#      store after the oris) gives retail's entry block exactly, and spillsim keeps retail's
#      allocation with that pass-0 order (c5_m.py), but an asm store needs a register variable for
#      the address and c then is a separate node from the pool base (n1).
#  (b) preheader: retail builds ytab, crr, cbb, crg, cbg (the asm's first-use order), the pool is
#      crr, crg, cbb, cbg, ytab (the first-reference order); every way tried to name them in pool
#      order first without code or CSE failed (k1, l1, l2, l4, n2).
