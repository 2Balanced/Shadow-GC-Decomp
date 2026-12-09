"""cftcnv wave 63 (C5), round a: fn_8040977C on W62C5a's sh_mid_s (36 rows).  Question: is a
DEAD use (an assignment to a local nobody reads) still a use when round 0 builds its
interference graph?  If the liveness that round 0 colours from counts the dead instruction while
the instruction itself is deleted in that round, the used value is one more node live across the
loops in round 0 only (C8's "a node that exists in round 0 and is gone in the next round without
a stack slot")."""
import os
_h = os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cftcnv_W62C5a.py")
_ns = {"__file__": _h}
exec(open(_h, encoding="utf-8").read(), _ns)
F, MS, tx = _ns["F"], _ns["MS"], _ns["tx"]
SCORE = ["fn_8040977C"]
LOC = "    Sint32 bw, bh, x, skip, k;\n"
END = "    g2 = lbl_805DEFA0;\n"
TAIL = "        out1 += skip;\n    }\n"
def dead(at, stmt, decl="    Sint32 kk;\n"):
    return tx(MS, [(LOC, LOC + decl), (at, at + stmt)]) if at != TAIL else tx(MS, [(LOC, LOC + decl), (TAIL, "        out1 += skip;\n" + stmt.replace("    ", "        ", 1) + "    }\n")])
REPL = {"base": [], "ms": [(F, MS)]}
REPL["dk_end"] = [(F, dead(END, "    kk = k;\n"))]
REPL["dcpw_end"] = [(F, dead(END, "    kk = cpw;\n"))]
REPL["dk_row"] = [(F, dead(TAIL, "    kk = k;\n"))]
REPL["dcpw_row"] = [(F, dead(TAIL, "    kk = cpw;\n"))]
# the same under opt_dead_assignments off (round the function; under optimizewithasm off)
PR = "#pragma optimizewithasm off\nvoid fn_8040977C("
def nodead(s):
    return [(F, s), (PR, "#pragma opt_dead_assignments off\n" + PR), ("\n#pragma optimizewithasm reset\n/* SFX's conversion", "\n#pragma opt_dead_assignments reset\n#pragma optimizewithasm reset\n/* SFX's conversion")]
for _n in ("dk_end", "dcpw_end", "dk_row", "dcpw_row"):
    REPL["nd_" + _n] = nodead(REPL[_n][0][1])
REPL["nd_ms"] = nodead(MS)
# Results so far (rows, pprobe): base 165, ms 36 (= W62C5a sh_mid_s), dk_end/dcpw_end/dk_row/dcpw_row
# 36 and the nd_ forms 36: a dead C copy never reaches the allocator (alloctrace --ir: no MR; the
# optimizer removes it also under opt_dead_assignments off), so it is no lever.
# Round b: a dead ASM instruction (optimizewithasm off keeps asm as written, but the allocator
# deletes dead definitions when it builds its graph).  a_mrz: `mr kk, zero` after the row loop
# (kk never read); a_li: `li kx, 0` as an asm statement at the head of the inner body and
# `mr kk, kx` after the row loop.
DQ = "    register Uint32 g2;\n"
HEAD = "            for (k = 0; k < 1; k++) {}\n            asm {\n                lwz t25, 0x0(ys)\n"
REPL["a_mrz"] = [(F, tx(MS, [(DQ, DQ + "    register Sint32 kk;\n"), (END, "    asm {\n        mr kk, zero\n    }\n" + END)]))]
REPL["a_li"] = [(F, tx(MS, [(DQ, DQ + "    register Sint32 kk, kx;\n"), (END, "    asm {\n        mr kk, kx\n    }\n" + END),
                            (HEAD, "            for (k = 0; k < 1; k++) {}\n            asm {\n                li kx, 0\n            }\n            asm {\n                lwz t25, 0x0(ys)\n")]))]
# Results b: a_mrz 37 (321 instructions: the asm mr is kept, never deleted as dead), a_li 38 (322:
# li and mr both kept, and `mr kk, kx` was propagated to `li r0, 0`): asm instructions are never
# deleted by the allocator, so no dead asm use either.
# Round c: dead C computations that are not copies (does the dead-code pass run here?)
REPL["dadd_end"] = [(F, dead(END, "    kk = cpw + 7;\n"))]
REPL["dmul_end"] = [(F, dead(END, "    kk = cpw * 3;\n"))]
REPL["dadd_row"] = [(F, dead(TAIL, "    kk = cpw + 7;\n"))]
# Results c: dadd_end 36 and dadd_row 36 (removed before the allocator), dmul_end 69 (323
# instructions): a dead MULTIPLY reaches the allocator (`MULLI kk, cpw, 3` after the row loop);
# round 0 counts its use, so cpw is live across both loops in round 0 and round 0 spills SIX; the
# dead mulli is deleted after round 0 (gone in round 1).  But cpw itself (cost 5) is the cheapest
# spill, so it takes a slot (8) and the other five are as before.
# Round d: the dead multiply INSIDE the inner loop body (a loop weight makes its operand costly,
# so it is coloured in round 0 and v91 = cpw * 4 is the sixth spill); its other operand a value
# the asm changes (no hoisting).
IB = "            for (k = 0; k < 1; k++) {}\n            asm {\n                lwz t25, 0x0(ys)\n"
IE = "                addi pv1, pv1, 0x2\n            }\n"
def inner(stmt, at="head", src=MS):
    if at == "head":
        return tx(src, [(LOC, LOC + "    Sint32 kk;\n"), (IB, "            for (k = 0; k < 1; k++) {}\n" + stmt + "            asm {\n                lwz t25, 0x0(ys)\n")])
    if at == "pre":
        return tx(src, [(LOC, LOC + "    Sint32 kk;\n"), (IB, stmt + IB)])
    return tx(src, [(LOC, LOC + "    Sint32 kk;\n"), (IE, IE + stmt)])
for _x in ("cpw", "ypw"):
    for _at in ("head", "pre", "tail"):
        REPL["m_%s_%s" % (_x, _at)] = [(F, inner("            kk = %s * (Uint32)ys;\n" % _x, _at))]
# Results d: m_cpw_* 69 (cpw still spilled: its cost is 5, the dead use is not counted in the
# spill cost, only in the liveness), m_ypw_* 64 (the same with ypw).
# Round e: a dead CHAIN.  X = kk defined by a real-looking multiply inside the inner body (its def
# is live in round 0, weighted by the loop, so X is costly and is coloured), D = kd = kk * 3 dead
# after the loop.  Round 0 sees X live across the inner loop (the 35th node); D is deleted after
# round 0, so X's def is dead in round 1 (a degree-0 node) and goes too.
def chain(xdef, dstmt, at_d):
    s = tx(MS, [(LOC, LOC + "    Sint32 kk, kd;\n"), (IB, "            for (k = 0; k < 1; k++) {}\n" + xdef + "            asm {\n                lwz t25, 0x0(ys)\n")])
    return dead(at_d, dstmt, decl="") if False else (tx(s, [(at_d, at_d + dstmt)]) if at_d != TAIL else tx(s, [(TAIL, "        out1 += skip;\n" + dstmt.replace("    ", "        ", 1) + "    }\n")]))
REPL["x_ys_tail"] = [(F, chain("            kk = (Uint32)ys * 3;\n", "    kd = kk * 3;\n", TAIL))]
REPL["x_ys_end"] = [(F, chain("            kk = (Uint32)ys * 3;\n", "    kd = kk * 3;\n", END))]
REPL["x_cys_tail"] = [(F, chain("            kk = cpw * (Uint32)ys;\n", "    kd = kk * 3;\n", TAIL))]
REPL["x_cys_end"] = [(F, chain("            kk = cpw * (Uint32)ys;\n", "    kd = kk * 3;\n", END))]
# Results e: x_ys_tail 191, x_ys_end 191 (323 instructions), x_cys_tail/end 186: ROUND 0 SPILLS
# RETAIL'S SIX (bw, bh, the pool base, ypw*12, cpw*4, skip*64; frame slots 8..0x1c exactly as
# retail) and neither multiply is left in the code (D deleted after round 0, X's def after round 1).
# But the final round has no stall (27 clique neighbours + r1 = 28 < 29), so the pass order
# colours the clique out of retail's order (out0 r4, zero r0...).  build/t/sim.py (exact replay)
# on x_ys_end's final graph: retail's colours need a stall whose cost push is cpw*2 coloured last
# with r0 forbidden to the rest, or a cheap node N coloured last that takes the colour of one
# member W it does not interfere with (a copy of W kept live across the loops by a dead chain).
# Round f: on x_ys_end, cp = a copy of W (a declared local, not coalesced) live across the loops
# in rounds 0 and 1 through a dead chain of two (k1 = cp * 3 dead in round 1, k2 = k1 * 3 dead in
# round 0): cheapest at the final stall, coloured last with W's register, so `mr rW, rW` dies.
XE = REPL["x_ys_end"][0][1]
def cpw_(w, at="tab"):
    s = tx(XE, [(LOC, LOC + "    Sint32 k1, k2;\n    Float32 *cp;\n"), (END, "    k1 = (Sint32)cp * 3;\n    k2 = k1 * 3;\n" + END)])
    if at == "tab":
        return tx(s, [("        ystr2 = ypw * 8;\n", "        cp = %s;\n        ystr2 = ypw * 8;\n" % w)])
    return tx(s, [("    for (; y < bh; y++) {\n", "    cp = %s;\n    for (; y < bh; y++) {\n" % w)])
for _w in ("crr", "crg", "cbb", "cbg", "ytab"):
    REPL["cp_" + _w] = [(F, cpw_(_w))]
# Results f: cp_* 191 (324 instructions): cp (copy in the row-loop header, dead chain after the
# row loop) is live from the function entry on the bh <= 0 path (the first loop test jumps to the
# compare), so it interferes with W's definition and is spilled (cost 8).
# Round g: the dead chain at the row-loop tail (cp live from the header to the tail only).
def cpt(w, chain="    k1 = (Sint32)cp * 3;\n    k2 = k1 * 3;\n", ty="Float32 *"):
    s = tx(XE, [(LOC, LOC + "    Sint32 k1, k2;\n    %scp;\n" % ty), ("        ystr2 = ypw * 8;\n", "        cp = %s;\n        ystr2 = ypw * 8;\n" % w)])
    return tx(s, [(TAIL, "        out1 += skip;\n" + chain.replace("    ", "        ") + "    }\n")])
for _w in ("crr", "crg", "cbb", "cbg", "ytab"):
    REPL["ct_" + _w] = [(F, cpt(_w))]
for _w in ("zero", "ystr", "ystr2"):
    REPL["ct_" + _w] = [(F, cpt(_w, ty="Sint32 "))]
# Results g: ct_* 186..227: the copy is propagated away (cp replaced by W) and the loop-invariant
# dead multiply hoisted to the preheader.  build/t/exp3.py (sim on x_ys_end's graphs): a node N
# adjacent to every final-round clique member but one W (W a declared register variable with a
# physical neighbour), numbered above the clique (a temporary, not a first lifetime), gives
# retail's colours exactly (bad 0: N is pushed before the clique, which then cascades in index
# order, and N takes W's register last) and keeps round 0's six spills.
# Round h: N as a copy of W that copy propagation must not remove; the dead chain on a loop-variant
# value (ys) so nothing is hoisted.  Variants with opt_propagation off round the function.
PRP = "#pragma optimizewithasm off\nvoid fn_8040977C("
def noprop(s):
    return [(F, s), (PRP, "#pragma opt_propagation off\n" + PRP), ("\n#pragma optimizewithasm reset\n/* SFX's conversion", "\n#pragma opt_propagation reset\n#pragma optimizewithasm reset\n/* SFX's conversion")]
CH = "    k1 = (Sint32)cp * (Sint32)ys;\n    k2 = k1 * 3;\n"
for _w in ("crr", "pu1", "out0"):
    _ty = "Float32 *" if _w == "crr" else ("Uint16 *" if _w == "pu1" else "Uint32 *")
    _s = cpt(_w, chain=CH, ty=_ty)
    REPL["cy_" + _w] = [(F, _s)]
    REPL["cyn_" + _w] = noprop(_s)
# Results h: cy_* 187..191, cyn_* the same: the copy is propagated also under opt_propagation off
# (trace: k1 = crr * ys).  A chain inside one block dies in one round (k1 and k2 both in the row
# tail were deleted after round 0); across blocks it dies one link per round.
# Round i: N as the TEMPORARY of an expression W is assigned from, CSE'd with a second use of the
# same expression in a dead chain (k1 at the row tail, k2 after the row loop), so the temporary
# stays live across the loops in rounds 0 and 1 and W is a copy of it.
def chain2(expr):
    s = tx(XE, [(LOC, LOC + "    Sint32 k1, k2;\n"), (END, "    k2 = k1 * 3;\n" + END)])
    return tx(s, [(TAIL, "        out1 += skip;\n        k1 = (Sint32)(%s) * (Sint32)ys;\n    }\n" % expr)])
REPL["ce_ystr"] = [(F, chain2("ypw * 4"))]
REPL["ce_ystr2"] = [(F, chain2("ypw * 8"))]
REPL["ce_crr"] = [(F, chain2("lbl_805DEFA4"))]
REPL["ce_ytab"] = [(F, chain2("lbl_805DFFC0"))]
REPL["ce_cpw2"] = [(F, chain2("cpw << 1"))]
# Results i: ce_* 191: CSE reuses the VARIABLE (k1 = ystr * ys), no temporary.
# Round j: W assigned FROM a later lifetime kq (temp range, numbered above the declared band):
# `kq = expr; W = kq;` in the row loop (kq's first lifetime a dead `kq = 0;` in the prologue),
# kq kept live by a dead chain across blocks (k2 at the row tail, k3 after the row loop).
def lat(wline, expr, ty="Sint32 ", w=None):
    w = w or wline.split("=")[0].strip()
    s = tx(XE, [(LOC, LOC + "    Sint32 k2, k3;\n    %skq;\n" % ty), (END, "    k3 = k2 * 3;\n" + END),
                ("    zero = 0;\n", "    kq = 0;\n    zero = 0;\n"),
                ("        %s\n" % wline, "        kq = %s;\n        %s = kq;\n" % (expr, w))])
    return tx(s, [(TAIL, "        out1 += skip;\n        k2 = (Sint32)kq * (Sint32)ys;\n    }\n")])
REPL["lt_ystr"] = [(F, lat("ystr = ypw * 4;", "ypw * 4"))]
REPL["lt_ystr2"] = [(F, lat("ystr2 = ypw * 8;", "ypw * 8"))]
REPL["lt_crr"] = [(F, lat("crr = lbl_805DEFA4;", "lbl_805DEFA4", ty="Float32 *"))]
REPL["lt_ytab"] = [(F, lat("ytab = lbl_805DFFC0;", "lbl_805DFFC0", ty="Float32 *"))]
REPL["lt_cbg"] = [(F, lat("cbg = lbl_805DFBA4;", "lbl_805DFBA4", ty="Float32 *"))]
# Results j: lt_crr 181, lt_ystr/lt_ystr2/lt_ytab 183, lt_cbg 185 (323-324 instructions): still
# retail's six round-0 spills, but kq is numbered in the declared band (its first lifetime, the
# dead `kq = 0;`, is a local variable), not above the clique, so it is pushed with the clique
# instead of before it.  Best of the dead-chain family; sh_mid_s (36) stays the best overall.
# Simulator findings to carry forward (build/t/exp3.py, nothing compiled):
#  - final round: a node N adjacent to every clique member but one W, numbered ABOVE the clique,
#    gives retail's colours for every W except sh_mid_s v45-v47, v53-v55, v62, v64, v66
#    (t15-t17, t23-t25, t12, t10, t8; nine of the fourteen members with no r0 edge);
#    numbered BELOW the clique it works only for W = cpw * 2 and only with one extra physical
#    neighbour, any one of r2-r13 (an r0 edge does not do it).
#  - round 0 without the dead chain (sh_mid_s graph): N above the clique, adjacent to every member
#    but t9 (ms v65), cost >= 40 (inner-loop uses) and one physical r3 edge, spills exactly
#    retail's six [40, 41, 74, 90, 91, 93]; with W = cpw * 2 and low cost N itself is spilled.
#  So the missing node is most likely a compiler TEMPORARY (CSE or hoisted invariant), used in
#  the inner loop, live across both loops beside every asm register but t9, that shares r9 with
#  t9 in the final colouring.  Not yet found in source; budget spent (about 55 compiles this wave).
