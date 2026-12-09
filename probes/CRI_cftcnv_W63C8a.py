"""cftcnv wave 63 (C8): fn_804091B4.  Built on W61C5f's all-variable model (gen(order)) and W62C8a.
Question: which node exists in allocation round 0 and is gone in round 1 without a stack slot?
Lead: retail's `lis r6, lbl_805DEFA0@ha` sits between the asm statement's li and oris, where pass 1
schedules fn_8040977C's spill reload of c (lwz r5, 0x10(r1)): it reads as a REMATERIALISED spill.
A pointer c = &lbl_805DEFA0 whose addi add propagation folds into both accesses (stw/lwz @l(c))
leaves the lis as a node live over both loops in round 0, single rematerialisable def."""
import os
_W = os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cftcnv_W61C5f.py")
_g = {"__file__": _W}
exec(open(_W).read(), _g)
F, gen, ORD_R, CUR, TEMPS, ANN1 = _g["F"], _g["gen"], _g["ORD_R"], _g["CUR"], _g["TEMPS"], _g["ANN1"]
HEAD_P, BODY_T, TAIL, LOOP, LOC = _g["HEAD_P"], _g["BODY_T"], _g["TAIL"], _g["LOOP"], _g["LOC"]
SCORE = ["fn_804091B4"]
OZ = ORD_R + ["zero", "g", "q", "g2"]


def rep(s, old, new, n=1):
    assert s.count(old) == n, (old, s.count(old))
    return s.replace(old, new)


# c: the GQR word's address as a pointer (plain local, declared after the others)
def with_c(head=HEAD_P, tail=TAIL, locals_=LOC, cdecl="    Uint32 *c;\n", cset="    c = &lbl_805DEFA0;\n",
           at="    ut = tbl + 0x100;\n"):
    head = rep(head, "    lbl_805DEFA0 = g;\n", "    *c = g;\n")
    head = rep(head, at, cset + at)
    tail = rep(tail, "    g2 = lbl_805DEFA0;\n", "    g2 = *c;\n")
    return dict(head=head, tail=tail, locals_=locals_ + cdecl)


REPL = {"base": []}
REPL["or_zgq"] = [(F, gen(OZ))]
REPL["c_or_zgq"] = [(F, gen(OZ, **with_c()))]

# --- asm volatile (found here: test units build/t/mini/t3.c) ---------------------------------------
# Under optimizewithasm ON (the default) a plain asm statement is scheduled with the C code (retail's
# GQR save: mfspr r0; li r7, 4; lis r6; oris r7; stw r0; mtspr: the C store between the asm's li and
# oris), while `asm volatile { ... }` keeps its instructions as written.  So: no pragma, the GQR save
# and restore as plain asm statements, the block body as one asm volatile statement.
import re as _re
PRAG = "#pragma optimizewithasm off\n"
BODY0 = F[F.index("            asm {\n                lwz r16, 0x0(ys)"):F.index("            }\n        }\n        ys += ypw * 3;") + len("            }\n")]
BODY0_T = _re.sub(r"\br(9|1[5-9]|2[0-5]|28)\b", lambda m: "t" + m.group(1), BODY0)
BODYV_T = BODY0_T.replace("            asm {\n", "            asm volatile {\n", 1)
LOCV = "    Sint32 bw, bh, y, x, skip;\n    Uint32 ypw, cpw;\n    Uint32 *p;\n"
def genv(order, head=HEAD_P, body=BODYV_T, tail=TAIL, loop=LOOP, locals_=LOCV):
    return gen(order, head=head, body=body, tail=tail, loop=loop, locals_=locals_)
REPL["v_or_zgq"] = [(PRAG + F, genv(OZ))]
_wc = with_c(locals_=LOCV)
REPL["v_c_or_zgq"] = [(PRAG + F, genv(OZ, head=_wc["head"], tail=_wc["tail"], locals_=_wc["locals_"]))]

# inner/outer loop forms on v_or_zgq (does the CTR conversion leave a dead use that keeps a value
# live over the inner loop in round 0 only?  The allocator's dead-code pass, 0x57C110, runs every
# round on liveness computed before it, so a dead use after the loop lengthens a value in round 0
# only, and the next round deletes the value without a stack slot)
IN0 = "        for (x = 0; x < bw; x++) {\n"
def vloop(new, loop=LOOP, **kw):
    return [(PRAG + F, genv(OZ, loop=rep(loop, IN0, new), **kw))]
REPL["v_xdn"] = vloop("        for (x = bw; x > 0; x--) {\n")
REPL["v_xne"] = vloop("        for (x = bw; x != 0; x--) {\n")
REPL["v_xwh"] = vloop("        x = bw;\n        while (x--) {\n")
REPL["v_xneq"] = vloop("        for (x = 0; x != bw; x++) {\n")
# a dead use after the loop nest, kept by opt_dead_assignments off (test of the mechanism)
DEADTAIL = rep(TAIL, "    g2 = lbl_805DEFA0;\n", "    x = (Sint32)p;\n    g2 = lbl_805DEFA0;\n")
FNV = "void fn_804091B4(CftDst *dst, CftArg *arg, register CftEnt *tbl) {\n"
REPL["v_dead_p"] = [(PRAG + F, "#pragma opt_dead_assignments off\n" + genv(OZ, tail=DEADTAIL) + "#pragma opt_dead_assignments reset\n")]
REPL["v_dead_p_on"] = [(PRAG + F, genv(OZ, tail=DEADTAIL))]
# mechanism test: a dead asm instruction after the loops reading g (the mfspr result) - under
# optimizewithasm on, a plain asm instruction is IR; the allocator's dead-code pass deletes it in
# round 0 after liveness was computed with it, so g is live over both loops in round 0 only
DEADG = rep(TAIL, "    g2 = lbl_805DEFA0;\n", "    asm {\n        mr q, g\n    }\n    g2 = lbl_805DEFA0;\n")
REPL["v_deadg"] = [(PRAG + F, genv(OZ, tail=DEADG))]

# ---- inner-loop weight (build/t/costs.py; minis build/t/mini/t5..t12.c) ----
# Spill cost = sum over blocks of w * (defs + 2 uses) (0x57DB30, w = block+0x24).  In every model so far
# the block body (B6) has w = 8, the same as the row loop, so ystr/ystr2/zero/products all cost 33 and y
# 41 is never the cheapest.  A nested C loop gets w = 64; an inner loop whose body STARTS with an asm
# statement gets only 8 (mini g1 8; m1/m2, C after the asm, 8; m3, C before the asm, 64).  With w = 64
# the cheapest values are exactly those used only in the row loop: bh, bw, y and the four products.
# cl: the three loads that open the block as C (scheduled with the C around them).
LOADS = "            asm volatile {\n                lwz t16, 0x0(ys)\n                lhz t9, 0x0(pu0)\n                lhz t22, 0x0(pv0)\n"
BODY_CL = BODYV_T.replace(LOADS, "            t16 = *ys;\n            t9 = *pu0;\n            t22 = *pv0;\n            asm volatile {\n")
assert BODY_CL != BODYV_T
REPL["v_cl"] = [(PRAG + F, genv(OZ, body=BODY_CL))]
# ---- round-0-only pressure: stale liveness (theory) ----
# 0x57BFB0 per round: 0x57BA60 block liveness, then 0x57C110 walks each block backwards marking
# last uses and DELETING dead instructions (0x57B9C0), then 0x57C900 builds the interference from
# the block live-out sets computed BEFORE the deletions.  A dead instruction inside the row loop
# that reads a value from the entry block keeps that value live over both loops in round 0 only;
# if the value is a parameter register (precoloured, never pushed) its colour is lost to the whole
# clique in round 0: failures = 35 - 28 = 7 = the seven cheapest (bh, bw, y, the products) once
# the block loop has w = 64, and round 1 recomputes the liveness (r14 free).  The counting argument
# (failures are always cost pushes; a vanishing virtual node is cheap and takes one of them) rules
# out every virtual candidate.  Test: a dead induction-variable init reading dst (r3).
def vcl_loop(new):
    return [(PRAG + F, genv(OZ, body=BODY_CL, loop=rep(LOOP, IN0, new)))]
REPL["v_cl_xd"] = vcl_loop("        for (x = (Sint32)dst; x < (Sint32)dst + bw; x++) {\n")
REPL["v_cl_xa"] = vcl_loop("        for (x = (Sint32)arg; x < (Sint32)arg + bw; x++) {\n")
# mechanism check only (contrived): a dead assignment from dst at the top of the row loop, kept to
# the allocator by opt_dead_assignments off
LOOP_DK = rep(LOOP, "        ystr = ypw * 4;\n", "        k = (Sint32)dst;\n        ystr = ypw * 4;\n")
REPL["v_cl_dk"] = [(PRAG + F, "#pragma opt_dead_assignments off\n" + genv(OZ, body=BODY_CL, loop=LOOP_DK, locals_=LOCV + "    Sint32 k;\n") + "#pragma opt_dead_assignments reset\n")]

# Results (fn_804091B4; full rows / register-masked rows by build/t/run.py, retail 370 instructions;
# src base 133 full rows with 365 instructions; "r0 sp" = nodes that fail in allocation round 0):
#   or_zgq 230 / 45 (366): W61C5f's all-variable model; round 0 fails bh, bw, three products and zero
#     (rematerialised); y and cpw*2 survive (y r14 in round 1).
#   c_or_zgq 237 / 37: c = &lbl_805DEFA0 under optimizewithasm off: c is spilled to a slot, not folded.
#   v_or_zgq 231 / 47 (365): optimizewithasm ON, GQR save/restore as plain asm, block body as
#     `asm volatile` (kept as written).  `asm volatile` is accepted by GC/2.7; plain asm under ON is
#     scheduled with the C code; #pragma optimizewithasm is function-level (an inlined helper takes
#     the caller's state, a pragma inside a function changes all of it).  The skip scaling comes out as
#     retail's two shifts (skip*16, then *4) and p gives retail's mr r3, r17 shape.
#   v_c_or_zgq 236 / 48 (368): c under ON is spilled to 0x10 and reloaded for the save: mfspr r0;
#     li r7, 4; lwz r6, 16(r1); oris; stw r0, 0(r6) - retail fn_8040977C's GQR save, exactly.
#   v_xdn / v_xne 237 / 52 (370), v_xwh 234 / 55, v_xneq 231 / 47: a down-counting x stays as a dead
#     self-updating IV (mr x, bw / addi x, x, -1) live over the block loop: +1 member, but in every
#     round (so ystr2 spills, and the IV is in the code).
#   v_dead_p, v_dead_p_on, v_deadg 231 / 47: dead uses after the loops never reach the allocator
#     (removed by the optimizer; opt_dead_assignments off does not keep them), same as v_or_zgq.
#   v_cl 230 / 46 (366): the block's three opening loads as C.  The block loop now has w = 64:
#     zero (remat, cost 127) and ystr/ystr2 (257) are never pushed, round 0 fails exactly bh, bw and
#     the four products (all with slots), zero keeps r0 in round 1 as in retail, and y (41) is the
#     next cheapest - it is coloured r14.  With y's node removed from v_cl's last round
#     (build/t/dropy.py) the simulation leaves r14 free and gives retail's out0 r3, out1 r4, ys r6,
#     pu0 r7, pv0 r8 (the rest needs the declaration order tuned once the spill is reproduced).
#   v_cl_xd / v_cl_xa 300 / 54 (381): x = dst (arg) as the IV init keeps x and makes dst a real use
#     across the loops (9 round-0 failures).  v_cl_dk 230 / 46: the dead copy never reaches the
#     allocator either.
# Facts measured on the graphs (build/t/exp6.py, exp7.py, push.py, clique.py, vanish.py):
#   * round-0 clique = 34 virtual nodes + r5 (27 retail registers, y, bh, bw, 4 products): 3000 random
#     colouring orders all give exactly 6 failures, and no single added edge gives 7 (exp6, 0 hits).
#   * push order: lowest cost/degree; ties go to the HIGHEST index; the failures are exactly the cost
#     pushes coloured last.  A vanishing virtual node is cheap (its uses are gone or it is a remat),
#     so it takes one of the failures: with 35 + V members only 6 + V fail and y survives.
#   * declared locals spill to homes in reverse declaration order (first declared = highest
#     address), temporaries after them in spill order: retail's bh 0x8, bw 0xc, y 0x10 needs y
#     declared before bw before bh; the products 0x14..0x20 in index order (one round).
#   * coalescing (0x57C4B0) is aggressive (any copy whose ends do not interfere), every round.
#   * no instruction of this function has the variable-operand flag 8 (build/t/irflags.py).
# Best lead by name: v_cl (C before the block's asm statement, w = 64) plus one round-0-only unit of
# pressure; the only mechanism that survives the counting argument is a precoloured register (dst r3
# or arg r4) kept live by stale liveness: 0x57C900 builds the interference from the block live-out
# sets computed before 0x57C110 deletes dead instructions, so a dead instruction in the row loop that
# reads dst/arg costs the clique one colour in round 0 only.  No natural source found for it.

# ---- the source's own form (named-register asm, optimizewithasm off) with retail's mr and shifts ----
_FN = F[F.index("void fn_804091B4("):]
_FN = _FN[:_FN.index("\n}\n") + 3]
def srcv(*pairs):
    s = _FN
    for a, b in pairs:
        s = rep(s, a, b)
    return [(_FN, s)]
P_DECL = ("    Uint32 ypw, cpw;\n", "    Uint32 ypw, cpw;\n    Uint32 *p;\n")
P_SET = ("    out0 = arg->f00;\n", "    p = arg->f00;\n    out0 = p;\n")
P_USE = ("    out1 = out0 + 8;\n", "    out1 = p + 8;\n")
SK_SET = ("    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4;\n", "    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4 * 16;\n")
SK_USE0 = ("        out0 += skip * 16;\n", "        out0 += skip;\n")
SK_USE1 = ("        out1 += skip * 16;\n", "        out1 += skip;\n")
if P_SET[0] in _FN:   # the source before s_p was applied
    REPL["s_p"] = srcv(P_DECL, P_SET, P_USE)
    REPL["s_sk"] = srcv(SK_SET, SK_USE0, SK_USE1)
    REPL["s_psk"] = srcv(P_DECL, P_SET, P_USE, SK_SET, SK_USE0, SK_USE1)
else:                # applied (wave 63): the skip form on top of it
    REPL["s_p_sk"] = srcv(SK_SET, SK_USE0, SK_USE1)
# pprobe rows: base 133, s_p 131 (365; p coalesces with out0, no mr), s_sk 132 (366: the second
# shift), s_psk 133.  s_p applied to src (plausible: fn_8040977C reads arg->f00 the same way).
