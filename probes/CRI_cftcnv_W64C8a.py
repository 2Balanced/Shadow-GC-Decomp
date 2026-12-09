"""cftcnv wave 64 (C8): fn_804091B4.  Built on W63C8a's v_cl (all-variable model, optimizewithasm
on, the block body as `asm volatile`, its three opening loads as C so the block loop has w = 64).
Plan: y declared first (`Sint32 y, bw, bh, ...`: homes go in ascending node order and locals are
numbered in reverse declaration order, so retail's bh 8, bw 12, y 16 needs y numbered above bw
above bh), plus a dead multiply chain of W63C5a's kind (x_ys_end: `kk = (Uint32)ys * 3;` in the
block body, `kd = kk * 3;` after the row loop) that holds one register in round 0 only."""
import os
_W = os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cftcnv_W63C8a.py")
_g = {"__file__": _W}
exec(open(_W).read(), _g)
F, genv, OZ, BODY_CL, LOOP, TAIL, HEAD_P, PRAG, rep = (_g[k] for k in ("F", "genv", "OZ", "BODY_CL", "LOOP", "TAIL", "HEAD_P", "PRAG", "rep"))
SCORE = ["fn_804091B4"]

LOCY = "    Sint32 y, bw, bh, x, skip;\n    Uint32 ypw, cpw;\n    Uint32 *p;\n"
REPL = {"base": [], "v_cl": [(PRAG + F, genv(OZ, body=BODY_CL))]}
REPL["vy_cl"] = [(PRAG + F, genv(OZ, body=BODY_CL, locals_=LOCY))]

CL0 = "            t16 = *ys;\n"
END = "    g2 = lbl_805DEFA0;\n"


def chain(kdef, dstmt, at_k="head", at_d="end", locals_=LOCY, decl="    Sint32 kk, kd;\n", body=BODY_CL, order=OZ, loop=LOOP, head=HEAD_P):
    b = body
    if at_k == "head":
        b = rep(b, CL0, kdef + CL0)
    elif at_k == "mid":
        b = rep(b, "            asm volatile {\n", kdef + "            asm volatile {\n")
    t = TAIL
    if at_d == "end":
        t = rep(t, END, dstmt + END)
    elif at_d == "row":
        t = rep(t, "        out1 += skip;\n    }\n", "        out1 += skip;\n    " + dstmt + "    }\n")
    return [(PRAG + F, genv(order, body=b, tail=t, locals_=locals_ + decl, loop=loop, head=head))]


REPL["vy_k"] = chain("            kk = (Uint32)ys * 3;\n", "    kd = kk * 3;\n")
REPL["vy_km"] = chain("            kk = (Uint32)ys * 3;\n", "    kd = kk * 3;\n", at_k="mid")
REPL["vy_kr"] = chain("            kk = (Uint32)ys * 3;\n", "    kd = kk * 3;\n", at_d="row")

# ---- mixed naming: the asm keeps r18-r25 and r28 named (never touched by C in retail) and only the
# registers retail's prologue also gives C values (r9 skip, r15 cpw, r16 dst->f0C, r17 p) become
# register variables; K = 29 - 9 = 20 (r14 spare as in retail).
import re as _re2
_B0 = F[F.index("            asm {\n                lwz r16, 0x0(ys)"):F.index("            }\n        }\n        ys += ypw * 3;") + len("            }\n")]
def _mx_body(regs=(9, 15, 16, 17), body=_B0):
    pat = r"\br(%s)\b" % "|".join(str(r) for r in regs)
    return _re2.sub(pat, lambda m: "t" + m.group(1), body)
def mx(regs=(9, 15, 16, 17), decl_at="    register Sint32 zero;\n", decl=None, locals_old="    Sint32 bw, bh, y, x, skip;\n", locals_new="    Sint32 y, bw, bh, x, skip;\n", extra=()):
    s = F.replace(_B0, _mx_body(regs))
    d = decl if decl is not None else "".join("    register Sint32 t%d;\n" % r for r in regs)
    s = rep(s, decl_at, decl_at + d)
    s = rep(s, locals_old, locals_new)
    for a, b in extra:
        s = rep(s, a, b)
    return [(F, s)]
REPL["mx"] = mx()
REPL["mx_b"] = mx(locals_new="    Sint32 bw, bh, y, x, skip;\n")
REPL["mx_top"] = mx(decl_at="void fn_804091B4(CftDst *dst, CftArg *arg, register CftEnt *tbl) {\n")

# ---- how a memory local reaches the IR (r1 liveness): y volatile on vy_cl
REPL["vy_vol"] = chain("", "", at_k=None, at_d=None, decl="", locals_="    Sint32 bw, bh, x, skip;\n    volatile Sint32 y;\n    Uint32 ypw, cpw;\n    Uint32 *p;\n")

# ---- the source's own form (named asm registers, optimizewithasm off) + y first + the dead chain ----
# Named registers leave the allocator (K = 29 - 13 = 16), so the asm colours are retail's by
# construction; what is missing in src is one round-0 failure (y, r14 -> stmw r14).  kk = ys * 3 as C
# before the block's asm also gives the block loop w = 64 (C before the asm statement).
_ASM0 = "            asm {\n                lwz r16, 0x0(ys)"
_LOC0 = "    Sint32 bw, bh, y, x, skip;\n"
def nk(kdef="            kk = (Uint32)ys * 3;\n", dstmt="    kd = kk * 3;\n", at_k="head", at_d="end",
       locals_new="    Sint32 y, bw, bh, x, skip;\n", decl="    Sint32 kk, kd;\n", decl_after="    Uint32 *p;\n", extra=()):
    s = F
    if at_k == "head":
        s = rep(s, _ASM0, kdef + _ASM0)
    elif at_k == "rowtop":
        s = rep(s, "        for (x = 0; x < bw; x++) {\n", kdef.replace("            ", "        ", 1) + "        for (x = 0; x < bw; x++) {\n")
    if at_d == "end":
        s = rep(s, END, dstmt + END)
    elif at_d == "row":
        s = rep(s, "        out1 += skip * 16;\n    }\n", "        out1 += skip * 16;\n    " + dstmt + "    }\n")
    s = rep(s, _LOC0, locals_new)
    if decl:
        s = rep(s, decl_after, decl_after + decl)
    for a, b in extra:
        s = rep(s, a, b)
    return [(F, s)]
REPL["n_y"] = nk(at_k=None, at_d=None, decl="")
REPL["n_k"] = nk()
REPL["n_kb"] = nk(locals_new=_LOC0)
REPL["n_kr"] = nk(at_d="row")
# named-form spillsim (build/t/h.py): base 35, n_y 35 [6,1,0] r14; n_k / n_kb / n_kr 35 [7,0] but
# r14 still used: the named form can never give retail's prologue, which uses r9, r15, r16, r17 for C
# values (skip, cpw, dst->f0C, p) - named registers leave the allocator for the whole function.
# mixed naming + the chain (block opens with C -> w = 64):
_MXA = "            asm {\n                lwz t16, 0x0(ys)"
_KX = ((_MXA, "            kk = (Uint32)ys * 3;\n" + _MXA), (END, "    kd = kk * 3;\n" + END), ("    Uint32 *p;\n", "    Uint32 *p;\n    Sint32 kk, kd;\n"))
REPL["mx_k"] = mx(extra=_KX)
REPL["mx_kt"] = mx(decl_at="void fn_804091B4(CftDst *dst, CftArg *arg, register CftEnt *tbl) {\n", extra=_KX)

# Results (fn_804091B4; pprobe rows, retail 370 instructions; spillsim by build/t/h.py: wrong-colour
# score, round spills, lowest saved register):
#   base 131 (365).  v_cl 228 (366), vy_cl 228 (366): y declared first changes nothing alone (y r14).
#   vy_k 212 (370): v_cl + y first + the dead chain (kk = (Uint32)ys * 3 at the block head, kd = kk * 3
#     after the row loop).  RETAIL'S SEVEN ROUND-0 SPILLS (bh, bw, y, cpw*2, ypw*12, cpw*4, skip*4),
#     ALL SEVEN HOMES (0x8..0x20), stmw r15 and 370 instructions; colours wrong (spillsim 31).
#     vy_km (kk before the asm, after the C loads) and vy_kr (kd at the end of the row body): 212, same.
#     The C loads come out lwz t16, (mulli kk), lhz pv0, lhz pu0 where retail has lwz, lhz pu0, lhz pv0.
#   mx 197 (363), mx_b 197, mx_top 188 (364): mixed naming (r18-r25, r28 named; t9, t15-t17 variables).
#   vy_vol 242 (368): a volatile local is LWZ/STW on r1 in the IR, so r1 is live (t15 gets the r1
#     edge in round 0 too); spills [5, 0], r14.
#   n_k 132 (368), n_kb / n_kr same in spillsim, n_y = base: the source's named form + the chain.
#   mx_k 172 (368): mixed naming + the chain: spillsim gives 7 spills, homes and stmw r15 right,
#     20 colours wrong at best over the declaration order (build/t/ann2.py, 3 seeds x 5000).
# Why the colours cannot follow (spillsim, build/t/h4.py, h6.py, cons*.py, ws*.py):
#   * retail hands out r15 last: t15 (the block's r15) must be coloured after every neighbour that
#     holds r0, r3-r12 or r16-r31 (else it takes the lower free one), so it is pushed FIRST.
#   * all-variable model, last round: deg(t15) = 26 values + r0 + r5 + r1 = 29 = K (r1 is live over the
#     loops from round 1 on: the spill code in the row loop reads it; round 0 has no r1 edges), and its
#     cost/degree (block weight 64) is far above the invariants', so neither the degree pass nor the cost
#     choice pushes it first.  Annealing the declaration order: 31 -> 29 wrong colours.
#   * splitting the asm scratch registers into webs (build/t/wsplit.py, a what-if model): 59 webs,
#     annealing 64 -> 45; a constructive order fails on long webs (t17.3, t17.5, t22.0, t23.2, t28.1
#     need a neighbour holding a lower register that never overlaps them).
#   * mixed naming (K = 20): the named r18-r25, r28 stay neighbours (deg 29 again) and the push order
#     is set by cost (u, v, zero, ystr, ystr2, pu0, pv0, pv1, pu1, vt, then t17, t16, t15, t9 by degree).
#   * the named form: registers named in an asm statement leave the allocator for the whole function,
#     so retail's prologue use of r9, r15, r16, r17 for C values (skip, cpw, dst->f0C, p) is out of reach.
# Lead for the next wave: the same graph with t15 at degree <= 28 in the last round, i.e. one value
# (or r1) not live across the block in retail's last round, with the spill code still in the row loop.
