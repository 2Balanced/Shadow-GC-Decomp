"""cftcnv wave 65 (C8): fn_804091B4 from W64C8a's vy_k (v_cl + y declared first + the dead chain kk/kd:
retail's seven round-0 spills, homes, stmw r15, 370 instructions, 212 rows).

What the matched fn_8040977C shows (spillsim on wave 65's src, build/t/a4.py): in its final round the
twin crr0 (a plain local numbered BELOW t15, live over both loops, adjacent to every loop value) is
pushed first in the pass after the prologue and spill-code nodes: that takes one off t15's degree
(29 -> 28), so the degree pass then pushes t15, t16, ... in ascending number order (retail's r15 last),
and crr0, coloured last, gets crr's own register (the copies crr = crr0 are no edge), so the copies
vanish as self-moves.  Here: the same twin on one of fn_804091B4's loop invariants W (W0 set before the
loops, W = W0 at the row head and at the end of the inner body)."""
import os
_W = os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cftcnv_W64C8a.py")
_g = {"__file__": _W}
exec(open(_W).read(), _g)
F, genv, OZ, BODY_CL, LOOP, TAIL, HEAD_P, PRAG, rep, LOCY = (_g[k] for k in ("F", "genv", "OZ", "BODY_CL", "LOOP", "TAIL", "HEAD_P", "PRAG", "rep", "LOCY"))
SCORE = ["fn_804091B4"]
REPL = {"base": [], "vy_k": _g["REPL"]["vy_k"]}
NL = chr(10)
KDEF = "            kk = (Uint32)ys * 3;" + NL
CL0 = "            t16 = *ys;" + NL
END = "    g2 = lbl_805DEFA0;" + NL
LOOP0 = "    for (y = 0; y < bh; y++) {" + NL
XL = "        for (x = 0; x < bw; x++) {" + NL
TYP = {"ut": "CftEnt *", "vt": "CftEnt *", "ystr": "Sint32 ", "ystr2": "Sint32 ", "zero": "Sint32 ",
       "u": "Uint16 *", "v": "Uint16 *", "ys": "Uint32 *"}


def build(head=HEAD_P, loop=LOOP, body=BODY_CL, tail=TAIL, locals_=LOCY, decl="    Sint32 kk, kd;" + NL, order=OZ,
          chain=True, extra=()):
    b, t = body, tail
    if chain:
        b = rep(b, CL0, KDEF + CL0)
        t = rep(t, END, "    kd = kk * 3;" + NL + END)
    s = genv(order, body=b, tail=t, locals_=locals_ + decl, loop=loop, head=head)
    for a, c in extra:
        s = rep(s, a, c)
    return [(PRAG + F, s)]


def twin(w, defs="head", at_row="top", at_inner="end", w0decl="after", order=OZ, extra=()):
    """W0 holds W's value; W = W0 in the row loop and at the end of the inner body.  defs: W0 set
    before the loops ("head") or at the top of the row loop ("row", hoisted by LICM)."""
    head, loop, body = HEAD_P, LOOP, BODY_CL
    ex = {"ut": "tbl + 0x100", "vt": "tbl + 0x200", "zero": "0", "ystr": "ypw * 4", "ystr2": "ypw * 8"}[w]
    if w in ("ut", "vt", "zero"):
        own = "    %s = %s;%s" % (w, ex, NL)
        head = rep(head, own, ("    %s0 = %s;%s" % (w, ex, NL)) if defs == "head" else "")
    else:
        own = "        %s = %s;%s" % (w, ex, NL)
        loop = rep(loop, own, "")
        if defs == "head":
            head = head + "    %s0 = %s;%s" % (w, ex, NL)
    cp = "        %s = %s0;%s" % (w, w, NL)
    row = ("        %s0 = %s;%s" % (w, ex, NL)) if defs == "row" else ""
    if at_row == "top":
        loop = rep(loop, LOOP0, LOOP0 + row + cp)
    else:
        loop = rep(loop, LOOP0, LOOP0 + row)
        loop = rep(loop, XL, cp + XL)
    if at_inner == "end":
        body = body + "            %s = %s0;%s" % (w, w, NL)
    decl = "    %s%s0;%s" % (TYP[w], w, NL)
    loc = LOCY + decl if w0decl == "after" else decl + LOCY
    return build(head=head, loop=loop, body=body, locals_=loc, order=order, extra=extra)


for _w in ("ut", "vt", "ystr", "ystr2", "zero"):
    REPL["tw_" + _w] = twin(_w)
for _w in ("ut", "vt"):
    REPL["twr_" + _w] = twin(_w, defs="row")
# Results a (spillsim, build/t/ss.py; colours wrong / spills per round): vy_k 31 [7,0]; tw_ut, tw_vt,
# tw_ystr, twr_ut, twr_vt 40, tw_ystr2 39 [7,0]: the plain-local twin is numbered below zero, so after the
# first pass it is pushed first and zero right after it: zero is coloured last-but-one and t15..t24
# (deg 30) are pushed last (t15 r31).  tw_zero 42 [6,0]: zero0 = 0 is constant-propagated.
# Final-round structure (build/t/a5.py): the 27 loop values are a complete clique; + R1 and R5 every
# member has degree 29 (t15..t24, t28, t9 also R0, the base-register rule), t25 28.  So t25 is pushed in
# the first pass (then t28, t9), and coloured late.  Retail needs ONE MORE clique member X (t25 29,
# nothing pushed in pass 1) that is pushed first in pass 2 (after the prologue and spill-code nodes)
# and takes one off t15: X numbered between zero and t15 (zero, visited first, stays at 29 and is
# pushed in pass 3, coloured first: r0), and X a copy-only twin of a loop invariant W, so that X,
# coloured last, gets W's own register (no edge between a copy's ends) and the copies vanish.
_gen = genv.__globals__["gen"]
_gen.__globals__["TY"].update({"ut0": "CftEnt *", "vt0": "CftEnt *", "ystr0": "Sint32 ", "ystr20": "Sint32 "})


def twr(w, defs="head", at_row="top", order=None, extra=()):
    """twin() with W0 a register variable numbered just above zero (declared after t15)."""
    o = list(order or OZ)
    o.insert(o.index("zero"), w + "0")
    s = twin(w, defs=defs, at_row=at_row, order=o, extra=extra)[0][1]
    s = rep(s, "    %s%s0;%s" % (TYP[w], w, NL), "")
    return [(PRAG + F, s)]


for _w in ("ut", "vt", "ystr", "ystr2"):
    REPL["xr_" + _w] = twr(_w)
    REPL["xrr_" + _w] = twr(_w, defs="row")
# Results b: xr_ut 42, xrr_ut 40, xr_vt 42, xrr_vt 40, xr_ystr 40, xrr_ystr 40, xr_ystr2 39, xrr_ystr2 40
# ([7,0] all).  With X, t15..t24 have 30 (X + 26 + R0, R1, R5), so pushing X leaves t15 at 29 and the
# cascade starts at t25 (28 + X - X).  t15's base degree must be 28: its only R0 edge is the Q3 segment
# `add r15, tbl, r16; lfs f9, 0x4(r15)` (the one base use of r15).  s15: that segment through its own
# placeholder (s15, also r15 in retail: it never overlaps t15); its range is two instructions, so it is
# pushed in the first pass and coloured last, taking r15 once t15 has had it handed out.
_gen.__globals__["TY"].update({"s15": "Sint32 "})
S15 = (("                add t15, tbl, t16" + NL, "                add s15, tbl, t16" + NL),
       ("                lfs f9, 0x4(t15)" + NL, "                lfs f9, 0x4(s15)" + NL))


def with_s15(o):
    o = list(o)
    o.insert(o.index("t15") + 1, "s15")
    return o


REPL["s15"] = build(order=with_s15(OZ), extra=S15)
for _w in ("ut", "vt", "ystr", "ystr2"):
    REPL["sx_" + _w] = twr(_w, order=with_s15(OZ), extra=S15)
    REPL["sxr_" + _w] = twr(_w, defs="row", order=with_s15(OZ), extra=S15)
# Results c (spillsim / pprobe rows): s15 25 / 133; sx_ut 21; sxr_ut 12 / 40; sx_vt 22; sxr_vt 12 / 76;
# sx_ystr 12 / 56; sxr_ystr 12 / 39 (BEST); sx_ystr2 12 / 56; sxr_ystr2 12.  In sxr_ystr every loop
# value has retail's register (zero r0, out0..ut r3..r12, vt..t15 r31..r15, s15 r15) and the twin's
# copies vanish (ystr0 r26 = ystr).  Left: the prologue (registers and order, the GQR block, y = 0's li/stw
# early), the pv1/pu1 add operand order, the block's C loads (lhz pv0 before lhz pu0), three
# extrwi/clrlwi + slwi pairs forwarded into rlwinm, and `addi out1, out1, 0x40` sunk to the block end:
# both are the peephole (research-notes wave 59 R1: it sinks an ADDI past non-ADDI instructions that do
# not touch its register to the branch), so retail's fn_804091B4 reads as compiled with the peephole off.
def pk(v, pre="#pragma peephole off" + NL, post="#pragma peephole reset" + NL):
    (a, s), = v
    return [(a, pre + s + post)]


REPL["pk_ystr"] = pk(REPL["sxr_ystr"])
REPL["pk_ut"] = pk(REPL["sxr_ut"])
# Results d: pk_ystr 36 / pk_ut 37 rows (372 instructions): peephole off keeps the three shift pairs and
# addi out1 in place as retail, but the GQR word's address is then lis + addi + stw 0 (and lis + addi +
# lwz 0 at the end): retail's lbl@l folding is the peephole's, so the peephole was ON in retail.
# Round e: peephole on, the asm volatile statement split by an empty constant loop (C5's fn_8040977C
# lever, there under optimizewithasm off) at the two shift pairs and after addi out1 (an ADDI at the end
# of its block has nothing to sink past).
I16 = " " * 16
KLOOP = "            for (k = 0; k < 1; k++) {}" + NL


def cuts(v, at=(("extrwi t9, t16, 8, 8", "slwi t18, t9, 4"), ("lfsx f4, tbl, t18", "slwi t17, t23, 4"),
                 ("addi out1, out1, 0x40", "subf ys, ystr2, ys")), kl=KLOOP, opener="asm volatile {", kdecl="    Sint32 k;" + NL):
    (a, s), = v
    for b, c in at:
        o = I16 + b + NL + I16 + c + NL
        s = rep(s, o, I16 + b + NL + "            }" + NL + kl + "            " + opener + NL + I16 + c + NL)
    if kdecl:
        s = rep(s, "    Uint32 *p;" + NL, "    Uint32 *p;" + NL + kdecl)
    return [(a, s)]


REPL["cut3"] = cuts(REPL["sxr_ystr"])
REPL["cut2"] = cuts(REPL["sxr_ystr"], at=(("extrwi t9, t16, 8, 8", "slwi t18, t9, 4"), ("lfsx f4, tbl, t18", "slwi t17, t23, 4")))
REPL["cutl3"] = cuts(REPL["sxr_ystr"], kl="", kdecl="")   # two asm volatile statements, nothing between
# Results e: cut3 34 rows (370; the block is retail's but for the C loads' order), cutl3 39 (two asm
# volatile statements alone do not end the block), cut2 not built.  Under optimizewithasm ON the empty
# loop still ends the pcode block.
# Round f, on cut3: (1) dst and arg as pointers to const (C5's fn_8040977C closer: no alias edge from
# the GQR store to the dst->f0C load); (2) pv1/pu1 as (cpw << 1) + v (C5: written operand order kept
# when one operand is a shift); (3) the three opening loads back in the asm (the dead kk multiply is C
# before the asm, so the block loop keeps w = 64); (4) y = 0 at the top as in fn_8040977C.
PROTO = "void fn_804091B4(CftDst *dst, CftArg *arg, register CftEnt *tbl);"
DEFN = "void fn_804091B4(CftDst *dst, CftArg *arg, register CftEnt *tbl) {"
CPROTO = "void fn_804091B4(const CftDst *dst, const CftArg *arg, register CftEnt *tbl)"


def mod(v, pairs=(), const=False):
    (a, s), = v
    for b, c in pairs:
        s = rep(s, b, c)
    out = [(a, s)]
    if const:
        out = [(a, rep(s, DEFN, CPROTO + " {"))] + [(PROTO, CPROTO + ";")]
    return out


PV = (("        pv1 = v + cpw;" + NL + "        pu1 = u + cpw;" + NL,
       "        pv1 = (Uint16 *)((cpw << 1) + (Uint32)v);" + NL + "        pu1 = (Uint16 *)((cpw << 1) + (Uint32)u);" + NL),)
LD = (("            t16 = *ys;" + NL + "            t9 = *pu0;" + NL + "            t22 = *pv0;" + NL + "            asm volatile {" + NL,
       "            asm volatile {" + NL + I16 + "lwz t16, 0x0(ys)" + NL + I16 + "lhz t9, 0x0(pu0)" + NL + I16 + "lhz t22, 0x0(pv0)" + NL),)
Y0 = (("    zero = 0;" + NL, "    zero = 0;" + NL + "    y = 0;" + NL), ("    for (y = 0; y < bh; y++) {", "    for (; y < bh; y++) {"))
C3 = REPL["cut3"]
REPL["f1"] = mod(C3, const=True)
REPL["f2"] = mod(C3, PV, const=True)
REPL["f3"] = mod(C3, PV + LD, const=True)
REPL["f4"] = mod(C3, PV + LD + Y0, const=True)
REPL["f5"] = mod(C3, PV + Y0, const=True)
REPL["f6"] = mod(C3, LD)
# Results f (spillsim wrong / rows): f1 6, f2 6, f3 6 / 18, f4 6 / 18, f5 6, f6 12.  const dst/arg
# gives the GQR block and the entry block's first loads as retail (12 -> 6 wrong); (2) and (3) give
# the row loop's adds and the block's loads.  Left: the entry block (dst->f0C r16, p r17, dst->f10 r15
# loaded after bh's addze, skip's addze r9 and its * 16 in place, ypw r8, y's li before skip's addze).
# Round h: fn_8040977C's prologue statement order (zero, y, bw, bh, u, p, out0, v, ypw, ys, cpw, out1,
# skip) with and without its dead `kd = (Sint32)u * 4;`.
PRO_F4 = ("    bw = (Sint32)dst->f0C / 4;" + NL + "    bh = (Sint32)arg->f08 / 4;" + NL +
          "    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4 * 16;" + NL + "    u = dst->f04;" + NL +
          "    v = dst->f08;" + NL + "    ypw = (Uint32)dst->f0C / 4;" + NL + "    ys = dst->f00;" + NL +
          "    p = arg->f00;" + NL + "    out0 = p;" + NL + "    cpw = (Uint32)dst->f10 / 2;" + NL + "    out1 = p + 8;" + NL)
ST = {"bw": "    bw = (Sint32)dst->f0C / 4;", "bh": "    bh = (Sint32)arg->f08 / 4;",
      "skip": "    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4 * 16;", "u": "    u = dst->f04;",
      "v": "    v = dst->f08;", "ypw": "    ypw = (Uint32)dst->f0C / 4;", "ys": "    ys = dst->f00;",
      "p": "    p = arg->f00;", "out0": "    out0 = p;", "cpw": "    cpw = (Uint32)dst->f10 / 2;",
      "out1": "    out1 = p + 8;", "du": "    kd = (Sint32)u * 4;"}


def pro(order, base=None):
    b = base or REPL["f4"]
    (a, s), = b[:1]
    s = rep(s, PRO_F4, "".join(ST[k] + NL for k in order))
    return [(a, s)] + list(b[1:])


C5O = ["bw", "bh", "u", "p", "out0", "v", "ypw", "ys", "cpw", "out1", "skip"]
REPL["h1"] = pro(C5O)
REPL["h2"] = pro(C5O[:3] + ["du"] + C5O[3:])
REPL["h3"] = pro(["bw", "bh", "u", "v", "ypw", "ys", "p", "out0", "cpw", "out1", "skip"])
# Results h (spillsim): h1 6, h2 6, h3 6 wrong: statement order alone does not move the entry block.
# build/t/eg.py (schedsim's pass-0 list scheduler on each statement order, temps renumbered in creation
# order, then spillsim) over every order and the 24 declaration orders of p/cpw/ypw/skip: best 2 wrong
# (ypw r7 / arg->f08 r8, swapped), always with ypw declared last and its statement before cpw's.
# Round g: dead statements in the entry block as pass-0 schedule levers (C5's `kd = (Sint32)u * 4;`).
DU = (("    u = dst->f04;" + NL, "    u = dst->f04;" + NL + "    kd = (Sint32)u * 4;" + NL),)
REPL["g1"] = mod(REPL["f4"][:1], DU) + REPL["f4"][1:]
# Results g: g1 best 3 wrong.  build/t/ep1.py re-runs pass 1 on a candidate pass-0 order with RETAIL's
# registers: only one pass-0 order gives retail's entry block (skip's shift after ypw's, cpw's and out1's,
# i.e. skip's statement after them), yet every numbering of that order colours 6 wrong.  Retail's
# `lwz r15,0x10(r3) / srwi r15,r15,1` and `addze r9,r4 / slwi r9,r9,4` keep one register across two
# steps: one variable holding both values.  Round t: cpw and skip in two steps.
CPW1 = (("    cpw = (Uint32)dst->f10 / 2;" + NL, "    cpw = (Uint32)dst->f10;" + NL),)
SKP1 = (("    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4 * 16;" + NL, "    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4;" + NL),)
LOOPY = "    for (; y < bh; y++) {"


def tail2(v, lines):
    (a, s), = v[:1]
    s = rep(s, LOOPY, "".join("    " + x + NL for x in lines) + LOOPY)
    return [(a, s)] + list(v[1:])


REPL["t1"] = tail2(mod(REPL["f4"][:1], CPW1) + REPL["f4"][1:], ["cpw /= 2;"])
REPL["t2"] = tail2(mod(REPL["f4"][:1], SKP1) + REPL["f4"][1:], ["skip *= 16;"])
REPL["t3"] = tail2(mod(REPL["f4"][:1], CPW1 + SKP1) + REPL["f4"][1:], ["cpw /= 2;", "skip *= 16;"])
# Results t (spillsim, eg.py search): t1 3, t2 3, t3 2 wrong; cpw r15 right once the load defines cpw.
# Left: dst->f0C's load wants r16, i.e. coloured after skip (r9) and cpw (r15) -> numbered below them,
# a declared local, not a temporary (temps are numbered above every local).  Round w: dst->f0C read
# once into a local.
W1 = (("    bw = (Sint32)dst->f0C / 4;" + NL, "    bw = w / 4;" + NL),
      ("    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4;" + NL, "    skip = ((Sint32)arg->f0C - w) / 4;" + NL),
      ("    ypw = (Uint32)dst->f0C / 4;" + NL, "    ypw = (Uint32)w / 4;" + NL),
      ("    zero = 0;" + NL, "    zero = 0;" + NL + "    w = (Sint32)dst->f0C;" + NL),
      ("    Uint32 ypw, cpw;" + NL, "    Uint32 ypw, cpw;" + NL + "    Sint32 w;" + NL))
REPL["w1"] = mod(REPL["t3"][:1], W1) + REPL["t3"][1:]
# Results w (eg.py + ep1.py: pass 0, allocation, pass 1 with retail's registers): w1 has statement
# orders and declaration orders with retail's allocation; with retail's entry-block order too
# (ep5.py hill climb) only one, w1's own statement order with `cpw /= 2;` right after cpw's load and
# ypw declared before skip (numbers p 38, w 39, cpw 40, skip 41, ypw 42).
X1 = (("    Sint32 y, bw, bh, x, skip;" + NL + "    Uint32 ypw, cpw;" + NL + "    Sint32 w;" + NL,
       "    Sint32 y, bw, bh, x;" + NL + "    Uint32 ypw;" + NL + "    Sint32 skip;" + NL + "    Uint32 cpw;" + NL + "    Sint32 w;" + NL),
      ("    cpw = (Uint32)dst->f10;" + NL + "    out1 = p + 8;" + NL + "    cpw /= 2;" + NL,
       "    cpw = (Uint32)dst->f10;" + NL + "    cpw /= 2;" + NL + "    out1 = p + 8;" + NL))
REPL["x1"] = mod(REPL["w1"][:1], X1) + REPL["w1"][1:]
# Results x: x1 MATCHES (0 rows, 370 instructions; spillsim: retail's allocation).
# Round r: each contrivance of x1 taken out alone, to keep only the needed ones.
KL = "            }" + NL + "            for (k = 0; k < 1; k++) {}" + NL + "            asm volatile {" + NL


def rx(pairs, base=None):
    b = base or REPL["x1"]
    (a, s) = b[0]
    for o, n in pairs:
        s = rep(s, o, n)
    return [(a, s)] + list(b[1:])


def drop_loop(n):
    (a, s) = REPL["x1"][0]
    i = -1
    for _ in range(n):
        i = s.index(KL, i + 1)
    return [(a, s[:i] + s[i + len(KL):])] + list(REPL["x1"][1:])


REPL["r_kl1"] = drop_loop(1)
REPL["r_kl2"] = drop_loop(2)
REPL["r_kl3"] = drop_loop(3)
REPL["r_pv"] = rx(((("        pv1 = (Uint16 *)((cpw << 1) + (Uint32)v);" + NL + "        pu1 = (Uint16 *)((cpw << 1) + (Uint32)u);" + NL),
                    ("        pv1 = v + cpw;" + NL + "        pu1 = u + cpw;" + NL)),))
REPL["r_y0"] = rx((("    w = (Sint32)dst->f0C;" + NL + "    y = 0;" + NL, "    w = (Sint32)dst->f0C;" + NL),
                   ("    for (; y < bh; y++) {", "    for (y = 0; y < bh; y++) {")))
REPL["r_cpw"] = rx((("    cpw = (Uint32)dst->f10;" + NL + "    cpw /= 2;" + NL, "    cpw = (Uint32)dst->f10 / 2;" + NL),))
REPL["r_skip"] = rx((("    skip = ((Sint32)arg->f0C - w) / 4;" + NL, "    skip = ((Sint32)arg->f0C - w) / 4 * 16;" + NL),
                     ("    skip *= 16;" + NL, "")))
REPL["r_const"] = [(REPL["x1"][0][0], REPL["x1"][0][1].replace(CPROTO, PROTO[:-1]))]
REPL["r_kk"] = rx((("            kk = (Uint32)ys * 3;" + NL, ""), ("    kd = kk * 3;" + NL, ""), ("    Sint32 kk, kd;" + NL, "")))
REPL["r_w"] = rx((("    w = (Sint32)dst->f0C;" + NL, ""), ("    bw = w / 4;", "    bw = (Sint32)dst->f0C / 4;"),
                  ("    skip = ((Sint32)arg->f0C - w) / 4;", "    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4;"),
                  ("    ypw = (Uint32)w / 4;", "    ypw = (Uint32)dst->f0C / 4;"), ("    Sint32 w;" + NL, "")))
# Results r (pprobe rows): r_kl1 1, r_kl2 2, r_kl3 2, r_pv 2, r_y0 0 (MATCH: y = 0 back in the for
# statement); spillsim: r_cpw 3, r_skip 1, r_const 5, r_kk 36, r_w 3 wrong.  r_y0 is the form for src.
Y = REPL["r_y0"]
REPL["r_s15"] = rx((("                add s15, tbl, t16" + NL, "                add t15, tbl, t16" + NL),
                    ("                lfs f9, 0x4(s15)" + NL, "                lfs f9, 0x4(t15)" + NL),
                    ("    register Sint32 s15;" + NL, "")), base=Y)
REPL["r_tw"] = rx((("        ystr0 = ypw * 4;" + NL + "        ystr = ystr0;" + NL, "        ystr = ypw * 4;" + NL),
                   ("            ystr = ystr0;" + NL, ""), ("    register Sint32 ystr0;" + NL, "")), base=Y)
# Results (spillsim): r_s15 32, r_tw 21 wrong: both needed.
# r_off: r_y0 under `#pragma optimizewithasm off` with plain asm statements, as fn_8040977C is.
_a, _s = REPL["r_y0"][0]
REPL["r_off"] = [(_a, "#pragma optimizewithasm off" + NL + _s.replace("asm volatile {", "asm {"))] + list(REPL["r_y0"][1:])
# Results: r_off 17 rows (optimizewithasm on with asm volatile is needed).  APPLIED: r_y0 is in src
# (dst->f0C's local named yp there; a local's name does not change the code), every contrived line
# commented; CRI/cftcnv flipped to Matching, ninja 0, main.dol OK, @55-@66 @68 @72 @132-@134 @177.
