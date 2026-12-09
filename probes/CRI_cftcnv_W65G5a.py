"""cftcnv wave 65 (G5): fn_804091B4 rewritten in fn_8040977C's W64C5a l3 style (transfer the
sibling whole): every asm GPR a register variable (t9, t15..t25, t28: placeholders named after
retail's registers), optimizewithasm off, the empty loops of W61C5f (inner head + two block cuts),
the dead multiply chain (kk = ys * 3 at the inner head, kd = kk * 3 after the row loop), a twin
for a table pointer, a dead use, the GQR li/oris as C round the C store, statement order."""
import os, re
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cftcnv.c"), newline="").read().replace("\r\n", "\n")
SCORE = ["fn_804091B4"]
a = SRC.index("void fn_804091B4(CftDst *dst, CftArg *arg, register CftEnt *tbl) {\n")
e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
I = "                "
KL = "            for (k = 0; k < 1; k++) {}\n"
i0 = F.index("            asm {\n                lwz r16, 0x0(ys)")
i1 = F.index("            }\n        }\n        ys += ypw * 3;")
BODY = F[i0:i1 + len("            }\n")]


def cut(body, before, after):
    o = I + before + "\n" + I + after + "\n"
    assert body.count(o) == 1, before
    return body.replace(o, I + before + "\n            }\n" + KL + "            asm {\n" + I + after + "\n")


def rep(s, old, new, n=1):
    assert s.count(old) == n, (old, s.count(old))
    return s.replace(old, new)


BODY_S = cut(cut(BODY, "extrwi r9, r16, 8, 8", "slwi r18, r9, 4"), "lfsx f4, tbl, r18", "slwi r17, r23, 4")
BODY_T = re.sub(r"\br(9|1[5-9]|2[0-5]|28)\b", lambda m: "t" + m.group(1), BODY_S)
TY = {"out0": "Uint32 *", "out1": "Uint32 *", "ys": "Uint32 *", "pu0": "Uint16 *", "pv0": "Uint16 *",
      "pv1": "Uint16 *", "pu1": "Uint16 *", "u": "Uint16 *", "v": "Uint16 *", "ut": "CftEnt *",
      "vt": "CftEnt *", "ystr": "Sint32 ", "ystr2": "Sint32 ", "zero": "Sint32 ", "g": "Uint32 ",
      "q": "Uint32 ", "g2": "Uint32 "}
for _t in ["t9", "t28"] + ["t%d" % i for i in range(15, 26)]:
    TY[_t] = "Sint32 "
# retail's registers in one colouring order: volatile ascending, then r31 down (W59C5s, W61C5f)
ORD_R = ["out0", "out1", "ys", "pu0", "pv0", "t9", "u", "v", "ut", "vt", "pu1", "pv1", "t28", "ystr2", "ystr"] + ["t%d" % i for i in range(25, 14, -1)]
OZ = ORD_R + ["zero", "g", "q", "g2"]
LOC = "    Sint32 y, bw, bh, x, k, kk, kd;\n    Uint32 ypw, cpw;\n    Sint32 skip;\n    Uint32 *p;\n"
HEAD = ("    ut = tbl + 0x100;\n    vt = tbl + 0x200;\n"
        "    asm {\n        mfspr g, GQR4\n    }\n    q = 4;\n    lbl_805DEFA0 = g;\n    q |= 0x40000;\n"
        "    asm {\n        mtspr GQR4, q\n    }\n"
        "    zero = 0;\n    y = 0;\n"
        "    bw = (Sint32)dst->f0C / 4;\n    bh = (Sint32)arg->f08 / 4;\n"
        "    u = dst->f04;\n    kd = (Sint32)u * 4;\n"
        "    p = arg->f00;\n    out0 = p;\n    v = dst->f08;\n"
        "    ypw = (Uint32)dst->f0C / 4;\n    ys = dst->f00;\n    cpw = (Uint32)dst->f10 / 2;\n"
        "    out1 = p + 8;\n"
        "    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4 * 16;\n")
LOOP = ("    for (; y < bh; y++) {\n        ystr = ypw * 4;\n        ystr2 = ypw * 8;\n"
        "        pu0 = u;\n        pv0 = v;\n"
        "        pv1 = (Uint16 *)((cpw << 1) + (Uint32)v);\n        pu1 = (Uint16 *)((cpw << 1) + (Uint32)u);\n"
        "        for (x = 0; x < bw; x++) {\n" + KL + "            kk = (Uint32)ys * 3;\n")
INEND = ""
TAIL = ("        }\n        ys += ypw * 3;\n        u += cpw * 2;\n        v += cpw * 2;\n"
        "        out0 += skip;\n        out1 += skip;\n    }\n"
        "    g2 = lbl_805DEFA0;\n    kd = kk * 3;\n    asm {\n        mtspr GQR4, g2\n    }\n}\n")


def gen(order=OZ, loc=LOC, head=HEAD, loop=LOOP, body=BODY_T, inend=INEND, tail=TAIL, extra=()):
    s = "void fn_804091B4(CftDst *dst, CftArg *arg, register CftEnt *tbl) {\n"
    s += "".join("    register %s%s;\n" % (TY[n], n) for n in order)
    s += loc + head + loop + body + inend + tail
    for o, n in extra:
        s = rep(s, o, n)
    return s


REPL = {"base": []}
REPL["a0"] = [(F, gen())]
# a0 (spillsim, build/t/g5_show.py): round 0 spills retail's seven (bh, bw, y, cpw*2, ypw*12, cpw*4,
# skip*4), homes 8..32, stmw r15, and round 0's colours are retail's; the final round (1) is not:
# t25 is never a base address (no r0 edge), so it has degree 28 = K - 1 there and is pushed in the
# first pass with t28 and t9 after it; zero (numbered lowest) is pushed first in the second pass, so
# u takes r0 and every saved colour shifts by four.
ZF = ["zero"] + ORD_R + ["g", "q", "g2"]
REPL["b1"] = [(F, gen(ZF))]
DECLK = "    Sint32 y, bw, bh, x, k, kk, kd;\n"
IEND = "            }\n        }\n        ys += ypw * 3;\n"


def twin(w, init, order=ZF, ty="CftEnt *", at_head=True, **kw):
    loc = DECLK + "    %s%s0;\n" % (ty, w) + "    Uint32 ypw, cpw;\n    Sint32 skip;\n    Uint32 *p;\n"
    head = rep(HEAD, "    %s = %s;\n" % (w, init), "    %s0 = %s;\n    %s = %s0;\n" % (w, init, w, w))
    tail = rep(TAIL, "        }\n        ys += ypw * 3;\n", "            %s = %s0;\n        }\n        ys += ypw * 3;\n" % (w, w))
    return gen(order, loc=loc, head=head, tail=tail, **kw)


REPL["b2_vt"] = [(F, twin("vt", "tbl + 0x200"))]
REPL["b2_ut"] = [(F, twin("ut", "tbl + 0x100"))]
# b1 (zero declared first): zero r0, then u r9 (t9 is pushed in pass 1 behind t25): 33.
# b2_vt / b2_ut (b1 + a twin w0 = tbl + 0x.00; w = w0; at entry, w = w0; at the inner body's end):
# round 0 spills u as an eighth value (41).
NOK = [("            kk = (Uint32)ys * 3;\n", ""), ("    kd = kk * 3;\n", "")]
REPL["b3_vt"] = [(F, twin("vt", "tbl + 0x200", extra=NOK))]
REPL["b3_ut"] = [(F, twin("ut", "tbl + 0x100", extra=NOK))]
# b3_vt / b3_ut (the twin without the chain): six round-0 spills, y and u in round 1 (62).
# Why no numbering of b1 can give retail's colours (build/t/g5_nb.py): the 27 values live in the
# block loop form a clique; under the assign rule its colour order is forced (zero, out0, out1, ys,
# pu0, pv0, t9, u, v, ut, then vt, pu1, pv1, t28, ystr2, ystr, t25 .. t15), so t15 must be pushed
# first of the clique; in the final round t15 has degree 29 = K (26 values + r0 + r5 + r1, r1 live
# over the loops through the spill code), so it never is: only t25 (never a base: no r0 edge,
# 28) can go first.  A numbering anneal on b1 (build/t/g5_ann.py): 32 -> 17 wrong at best.
# c: zero as the physical r0 (wave 60's r0p): r0 named in the asm statements leaves the allocator
# (K = 28), the GQR save and restore name r0 too (a C store cannot read r0), li r0 as an asm
# statement after the two loads retail issues before it.
ZR = [w for w in ORD_R] + ["q", "ga", "ga2"]
TY["ga"] = "Uint32 *"
TY["ga2"] = "Uint32 *"
SAVE0 = ("    asm {\n        mfspr r0, GQR4\n        li q, 4\n        lis ga, lbl_805DEFA0@ha\n        oris q, q, 4\n"
         "        stw r0, lbl_805DEFA0@l(ga)\n        mtspr GQR4, q\n    }\n")
REST0 = "    asm {\n        lis ga2, lbl_805DEFA0@ha\n        lwz r0, lbl_805DEFA0@l(ga2)\n        mtspr GQR4, r0\n    }\n}\n"
HEAD0 = ("    ut = tbl + 0x100;\n    vt = tbl + 0x200;\n" + SAVE0 +
         "    fw = (Sint32)dst->f0C;\n    fh = (Sint32)arg->f08;\n    asm {\n        li r0, 0\n    }\n    y = 0;\n"
         "    bw = fw / 4;\n    bh = fh / 4;\n"
         "    u = dst->f04;\n    kd = (Sint32)u * 4;\n"
         "    p = arg->f00;\n    out0 = p;\n    v = dst->f08;\n"
         "    ypw = (Uint32)fw / 4;\n    ys = dst->f00;\n    cpw = (Uint32)dst->f10 / 2;\n"
         "    out1 = p + 8;\n"
         "    skip = ((Sint32)arg->f0C - fw) / 4 * 16;\n")
LOC0 = "    Sint32 y, bw, bh, x, k, kk, kd, fw, fh;\n    Uint32 ypw, cpw;\n    Sint32 skip;\n    Uint32 *p;\n"
BODY0 = re.sub(r"\bzero\b", "r0", BODY_T)
TAIL0 = TAIL[:TAIL.index("    g2 = lbl_805DEFA0;\n")] + "    kd = kk * 3;\n" + REST0
REPL["c0"] = [(F, gen(ZR, loc=LOC0, head=HEAD0, body=BODY0, tail=TAIL0))]
# c0: K = 28, t15 and t25 both 28 = K in the final round (r0 still a live physical neighbour):
# u is cost-pushed in rounds 0 and 1 (32).
# How fn_8040977C's final round works (build/t/g5_show.py on main's matched src): its last-coloured
# node t15 is never a base (no r0 edge), degree 28; the twin crr0 (a plain local, numbered below
# every register variable) neighbours the whole clique but crr, so the clique sits at >= K through
# pass 1 and crr0 is pushed first in pass 2: the cascade then runs in declaration order.  Here t15
# is a base once (lfs f9, 0x4(r15) in the third quarter): with zero in r0 it has r0 twice (the r0
# edge and zero), so it is at K and can never be pushed first.
# d: the twin (vt or ut) + t15's base web as its own variable t15x (add t15x, tbl, t16 / lfs f9,
# 0x4(t15x)): t15 is then no base; t15x never overlaps t15, so coloured late it takes r15.
TY["t15x"] = "Sint32 "
SPLIT = [("                add t15, tbl, t16\n", "                add t15x, tbl, t16\n"),
         ("                lfs f9, 0x4(t15)\n", "                lfs f9, 0x4(t15x)\n")]
REPL["d1_vt"] = [(F, twin("vt", "tbl + 0x200", order=ZF + ["t15x"], extra=SPLIT))]
REPL["d1_ut"] = [(F, twin("ut", "tbl + 0x100", order=ZF + ["t15x"], extra=SPLIT))]
# d1_vt 38, d1_ut 39: round 1 cascades t15, t16, ... in declaration order, but the twin (set at
# entry) neighbours the dst/arg parameter registers r3/r4 too (30 after pass 1), so the pass stalls
# and u is cost-pushed (coloured last, r15).  fn_8040977C's crr0 is set in the row loop's preheader,
# after r3/r4 die.
# d2: the twin set from the pointer after the last use of dst/arg (`w0 = w;` after skip).


def twin2(w, order=ZF + ["t15x"], ty="CftEnt *", at="    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4 * 16;\n", extra=SPLIT, **kw):
    loc = DECLK + "    %s%s0;\n" % (ty, w) + "    Uint32 ypw, cpw;\n    Sint32 skip;\n    Uint32 *p;\n"
    head = rep(HEAD, at, at + "    %s0 = %s;\n" % (w, w))
    tail = rep(TAIL, "        }\n        ys += ypw * 3;\n", "            %s = %s0;\n        }\n        ys += ypw * 3;\n" % (w, w))
    return gen(order, loc=loc, head=head, tail=tail, extra=extra, **kw)


for _w in ("vt", "ut"):
    REPL["d2_" + _w] = [(F, twin2(_w))]
# d2_vt 37, d2_ut 38: the pass-0 scheduler lifts the copy w0 = w to just after the mtspr (no
# dependences), so w0 is live over the dst/arg loads again (r3, r4 edges): the same stall.
# d3: w0 = w at the head of the row loop (w is redefined in the inner loop, so it is neither hoisted
# nor propagated).
ROWH = "    for (; y < bh; y++) {\n"


def twin3(w, order=ZF + ["t15x"], ty="CftEnt *", at=ROWH, stmt=None, extra=SPLIT, loop=LOOP, **kw):
    loc = DECLK + "    %s%s0;\n" % (ty, w) + "    Uint32 ypw, cpw;\n    Sint32 skip;\n    Uint32 *p;\n"
    loop = rep(loop, at, at + (stmt or "        %s0 = %s;\n" % (w, w)))
    tail = rep(TAIL, "        }\n        ys += ypw * 3;\n", "            %s = %s0;\n        }\n        ys += ypw * 3;\n" % (w, w))
    return gen(order, loc=loc, loop=loop, tail=tail, extra=extra, **kw)


for _w in ("vt", "ut"):
    REPL["d3_" + _w] = [(F, twin3(_w))]
# d3_vt / d3_ut (spillsim 13, pprobe 35 rows each): round 1 runs t15 .. pu1, vt in declaration order
# after the twin: the loop's allocation is retail's (stmw r15, seven spills, homes); left: the
# colours of the entry block's temporaries (p, skip, cpw, ypw, the dst/arg loads) and the entry
# block's order (the GQR store, the dst->f0C load behind it), plus subf ys / addi out1 at the
# inner body's end.
# d4: d3 + C5's const on dst and arg (prototype too).
PROTO = "void fn_804091B4(CftDst *dst, CftArg *arg, register CftEnt *tbl);\n"
PROTO_C = "void fn_804091B4(const CftDst *dst, const CftArg *arg, register CftEnt *tbl);\n"
SIG = "void fn_804091B4(CftDst *dst, CftArg *arg, register CftEnt *tbl) {\n"
SIG_C = "void fn_804091B4(const CftDst *dst, const CftArg *arg, register CftEnt *tbl) {\n"


def cst(text):
    return [(PROTO, PROTO_C), (F, rep(text, SIG, SIG_C))]


for _w in ("vt", "ut"):
    REPL["d4_" + _w] = cst(twin3(_w))
# d4_vt / d4_ut (spillsim 9): the GQR save's order is now retail's; the entry block's temporaries
# still are not.  spillsim on d4_vt with the entry block's pre-allocation order changed by hand
# (build/t/g5_b2r.py): retail's allocation (0 wrong) needs (1) that order: retail's own final order
# with li y after the addi of out1 (lwz f0C, lwz f08, li zero, srawi, lwz f0C(arg), lwz p, addze bw,
# srawi, addze bh, lwz f10, subf, srawi, addze, lwz u, (kd), lwz v, srwi ypw, lwz ys, mr out0,
# addi out1, li y, srwi cpw, slwi skip), and (2) ypw numbered above the addze of skip (v90): the
# allocator colours ypw (r8) before that addze (r9) and the dst->f10 load (r15).  Locals are
# numbered below every temporary, so ypw must be a temporary (or skip, cpw and the dst->f0C load
# all locals: skip and cpw then share one register with their addze / lwz as in retail).
# e1: ypw declared in a block round the row loop, after skip (numbered when the block opens?).
LOC_E = "    Sint32 y, bw, bh, x, k, kk, kd;\n    Uint32 cpw;\n    Sint32 skip;\n    Uint32 *p;\n"
HEAD_E = rep(HEAD, "    ypw = (Uint32)dst->f0C / 4;\n", "")
LOOP_E = rep(LOOP, "    for (; y < bh; y++) {\n", "    {\n    Uint32 ypw;\n    ypw = (Uint32)dst->f0C / 4;\n    for (; y < bh; y++) {\n")
TAIL_E = rep(TAIL, "        out1 += skip;\n    }\n", "        out1 += skip;\n    }\n    }\n")


def twin_e(w, order=ZF + ["t15x"], ty="CftEnt *", loc=LOC_E, head=HEAD_E, loop=LOOP_E, tail=TAIL_E, extra=SPLIT, **kw):
    loc = loc.replace("    Sint32 y, bw, bh, x, k, kk, kd;\n", DECLK + "    %s%s0;\n" % (ty, w))
    loop = rep(loop, ROWH, ROWH + "        %s0 = %s;\n" % (w, w))
    tail = rep(tail, "        }\n        ys += ypw * 3;\n", "            %s = %s0;\n        }\n        ys += ypw * 3;\n" % (w, w))
    return gen(order, loc=loc, head=head, loop=loop, tail=tail, extra=extra, **kw)


REPL["e1_vt"] = cst(twin_e("vt"))
# e1_vt (spillsim 9): a block-scope local is numbered BELOW the function's locals (ypw v35).
# e2: the other way round: skip, cpw and the dst->f0C load as locals that keep their first value's
# register (skip = .../4; skip *= 16; cpw = dst->f10; cpw /= 2; w = dst->f0C), declared ypw, skip,
# cpw, w, p.
LOC_E2 = "    Uint32 ypw;\n    Sint32 skip;\n    Uint32 cpw;\n    Sint32 w;\n    Uint32 *p;\n"
HEAD_E2 = HEAD
for _o, _n in [("    bw = (Sint32)dst->f0C / 4;\n", "    w = (Sint32)dst->f0C;\n    bw = w / 4;\n"),
               ("    ypw = (Uint32)dst->f0C / 4;\n", "    ypw = (Uint32)w / 4;\n"),
               ("    cpw = (Uint32)dst->f10 / 2;\n", "    cpw = (Uint32)dst->f10;\n    cpw /= 2;\n"),
               ("    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4 * 16;\n", "    skip = ((Sint32)arg->f0C - w) / 4;\n    skip *= 16;\n")]:
    HEAD_E2 = rep(HEAD_E2, _o, _n)


def twin_e2(w, loc=LOC_E2, head=HEAD_E2, **kw):
    t = twin3(w, **kw)
    o = "    CftEnt *%s0;\n    Uint32 ypw, cpw;\n    Sint32 skip;\n    Uint32 *p;\n" % w
    return rep(rep(t, o, "    CftEnt *%s0;\n" % w + loc), HEAD, head)


REPL["e2_vt"] = cst(twin_e2("vt"))
# e2_vt (spillsim 2: only the two arg loads' registers swap, r6/r7 - the pass-0 order loads
# arg->f0C before arg->f08).  Which of the three changes are needed:
_E2P = {"w": ("    w = (Sint32)dst->f0C;\n    bw = w / 4;\n", "    bw = (Sint32)dst->f0C / 4;\n"),
        "c": ("    cpw = (Uint32)dst->f10;\n    cpw /= 2;\n", "    cpw = (Uint32)dst->f10 / 2;\n"),
        "s": ("    skip = ((Sint32)arg->f0C - w) / 4;\n    skip *= 16;\n", "    skip = ((Sint32)arg->f0C - w) / 4 * 16;\n")}
for _k in ("w", "c", "s", "cs"):
    _h = HEAD_E2
    _l = LOC_E2
    for _c in _k:
        _h = rep(_h, *_E2P[_c])
    if "w" in _k:
        _h = rep(rep(_h, "    ypw = (Uint32)w / 4;\n", "    ypw = (Uint32)dst->f0C / 4;\n"), "(Sint32)arg->f0C - w)", "(Sint32)arg->f0C - (Sint32)dst->f0C)")
        _l = rep(_l, "    Sint32 w;\n", "")
    REPL["e2%s_vt" % _k] = cst(twin_e2("vt", loc=_l, head=_h))
# e2w/e2c/e2s/e2cs_vt (each change undone): 5, 8, 5, 8 - all three are needed.
# e2_vt with li y moved anywhere after the dst->f10 load (by hand): 0 wrong.  In pass 0 li y takes
# the free second slot at cycle 6 (only the two li are ready there; the loads wait for the LSU).
# e3: the GQR store before q = 4 (lis first, li q a cycle later, the oris refused a cycle on the
# same register): mtspr then issues with the dst->f0C load, li zero takes cycle 6, and every later
# cycle has two better candidates than li y (as in fn_8040977C's pass 0).
GQR_A = "    q = 4;\n    lbl_805DEFA0 = g;\n    q |= 0x40000;\n"
GQR_B = "    lbl_805DEFA0 = g;\n    q = 4;\n    q |= 0x40000;\n"
REPL["e3_vt"] = cst(rep(twin_e2("vt"), GQR_A, GQR_B))
# e3_vt: spillsim 0 (retail's allocation), pprobe 2 rows: only addi out1 / subf ys at the inner
# body's end swap.  The asm has retail's order (addi ys, addi out1, subf ys, addi pu0 ...), but
# before pass 0 GC/2.7 moves the block's pointer increments (out1, pu0, pu1, pv0, pv1, out0) to its
# end, behind subf ys and the twin's copy vt = vt0 (pass-0 input #90..#98).  In fn_8040977C the
# text already has them last and its copy sits in the latch block.
# e4: an empty loop between addi out1 and subf ys (a block of its own for the increments' move).
CUT_E4 = (I + "addi out1, out1, 0x40\n" + I + "subf ys, ystr2, ys\n",
          I + "addi out1, out1, 0x40\n            }\n" + KL + "            asm {\n" + I + "subf ys, ystr2, ys\n")
REPL["e4_vt"] = cst(rep(rep(twin_e2("vt"), GQR_A, GQR_B), *CUT_E4))
# e4_vt: MATCH (pprobe rows=0, 370/370).
# Which contrived forms e4 still needs (each one undone, x_*):
E4P = REPL["e4_vt"]
E4 = E4P[1][1]


def e4x(*pairs):
    t = E4
    for o, n in pairs:
        t = rep(t, o, n)
    return [E4P[0], (F, t)]


_C1 = "                extrwi t9, t16, 8, 8\n            }\n" + KL + "            asm {\n                slwi t18, t9, 4\n"
_C2 = "                lfsx f4, tbl, t18\n            }\n" + KL + "            asm {\n                slwi t17, t23, 4\n"
REPL["x_kl"] = e4x((KL + "            kk = (Uint32)ys * 3;\n", "            kk = (Uint32)ys * 3;\n"))
REPL["x_chain"] = e4x(("            kk = (Uint32)ys * 3;\n", ""), ("    kd = kk * 3;\n", ""))
REPL["x_u"] = e4x(("    kd = (Sint32)u * 4;\n", ""))
REPL["x_twin"] = e4x(("        vt0 = vt;\n", ""), ("            vt = vt0;\n", ""), ("    CftEnt *vt0;\n", ""))
REPL["x_split"] = e4x(("    register Sint32 t15x;\n", ""), ("add t15x, tbl, t16", "add t15, tbl, t16"), ("lfs f9, 0x4(t15x)", "lfs f9, 0x4(t15)"))
REPL["x_cut1"] = e4x((_C1, "                extrwi t9, t16, 8, 8\n                slwi t18, t9, 4\n"))
REPL["x_cut2"] = e4x((_C2, "                lfsx f4, tbl, t18\n                slwi t17, t23, 4\n"))
REPL["x_pv"] = e4x(("        pv1 = (Uint16 *)((cpw << 1) + (Uint32)v);\n        pu1 = (Uint16 *)((cpw << 1) + (Uint32)u);\n",
                    "        pv1 = v + cpw;\n        pu1 = u + cpw;\n"))
REPL["x_const"] = [(F, E4P[1][1].replace(SIG_C, SIG))]
# x_kl 0, x_chain 34, x_u 0, x_twin 95, x_split 219, x_cut1 1, x_cut2 2, x_pv 2, x_const 18:
# the empty loop at the inner body's head and the dead kd = u * 4 are not needed.
REPL["x_klu"] = e4x((KL + "            kk = (Uint32)ys * 3;\n", "            kk = (Uint32)ys * 3;\n"), ("    kd = (Sint32)u * 4;\n", ""))
# x_klu (both undone): MATCH - the final form.  The shape changes of e2/e3 undone on x_klu (y_*):
XK = REPL["x_klu"][1][1]


def xk(*pairs):
    t = XK
    for o, n in pairs:
        t = rep(t, o, n)
    return [E4P[0], (F, t)]


REPL["y_w"] = xk(("    Sint32 w;\n", ""), ("    w = (Sint32)dst->f0C;\n    bw = w / 4;\n", "    bw = (Sint32)dst->f0C / 4;\n"),
                 ("    ypw = (Uint32)w / 4;\n", "    ypw = (Uint32)dst->f0C / 4;\n"), ("(Sint32)arg->f0C - w)", "(Sint32)arg->f0C - (Sint32)dst->f0C)"))
REPL["y_c"] = xk(("    cpw = (Uint32)dst->f10;\n    cpw /= 2;\n", "    cpw = (Uint32)dst->f10 / 2;\n"))
REPL["y_s"] = xk(("    skip = ((Sint32)arg->f0C - w) / 4;\n    skip *= 16;\n", "    skip = ((Sint32)arg->f0C - w) / 4 * 16;\n"))
REPL["y_q"] = xk((GQR_B, GQR_A))
# y_w 13, y_c 13, y_s 17, y_q 13: every shape change of e2/e3 is needed.
REPL["z_cut1"] = [E4P[0], (F, rep(XK, _C1, "                extrwi t9, t16, 8, 8\n                slwi t18, t9, 4\n"))]
REPL["z_cut2"] = [E4P[0], (F, rep(XK, _C2, "                lfsx f4, tbl, t18\n                slwi t17, t23, 4\n"))]
# z_cut1 1 row (the peephole merges extrwi t9 / slwi t18 into rlwinm r18, r16, 20, 20, 27),
# z_cut2 2 rows (slwi t17, t23 / slwi t17, t15 merged with the clrlwi before them): both body cuts
# are needed.
# STOPPED here on the coordinator's word (C8 matched fn_804091B4 first; src left as it was).
# G5's matching form = x_klu: e4_vt without the inner-head empty loop and the dead kd = u * 4.
# It needs, each proven by undoing it: const dst/arg (18 rows without), the vt0 twin (95), the t15x
# split of t15's base web (219), the kk/kd chain (34), the empty loop between addi out1 and
# subf ys (2), the two W61C5f body cuts (1, 2), the shift-first pv1/pu1 add (2), w for dst->f0C (13),
# cpw = dst->f10; cpw /= 2 (13), skip = .../4; skip *= 16 (17), the GQR store before q = 4 (13).
