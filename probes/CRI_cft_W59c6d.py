# Wave 59 (C6): fn_8040A0E0 on W59c6c's o1 order (87 rows). Left: s1 += src gives `add s1,s1,src`
# (retail: src first), and each row's `sN += 4` is add-propagated into the next row's displacements
# (retail keeps addi 4; add). Whole-body variants of the tile.
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cft_W59c6c.py")).read())
I = "            "
TILE0 = None
def base_text():
    return open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build", "pprobe", "o1", "cft.c"),
                encoding="utf-8").read()
_o1 = REPL["o1"]
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), encoding="utf-8").read()
for o, n in _o1:
    _src = _src.replace(o, n, 1)
A0 = _src.index("            s1 = pitch - 4;\n")
A1 = _src.index("            out += 16;\n", A0)
TILE = _src[A0:A1]
def row1():
    return (I + "a = tbl[*src++] << 24;\n" + I + "a |= tbl[*src++] << 8;\n" + I + "b = tbl[*src++] << 24;\n" +
            I + "b |= tbl[*src++] << 8;\n" + I + "out[0] = out[0] & (a | 0xFF00FF);\n" + I + "out[1] = out[1] & (b | 0xFF00FF);\n")
def rowx(p, k):
    return (I + "a = (tbl[((Uint8 *)%s)[0]] << 24) | (tbl[((Uint8 *)%s)[1]] << 8);\n" % (p, p) +
            I + "b = (tbl[((Uint8 *)%s)[2]] << 24) | (tbl[((Uint8 *)%s)[3]] << 8);\n" % (p, p) +
            I + "out[%d] = out[%d] & (a | 0xFF00FF);\n" % (2 * k, 2 * k) + I + "out[%d] = out[%d] & (b | 0xFF00FF);\n" % (2 * k + 1, 2 * k + 1))
def rowpi(p, k):
    q = "*(Uint8 *)%s++" % p
    return (I + "a = (tbl[%s] << 24) | (tbl[%s] << 8);\n" % (q, q) + I + "b = (tbl[%s] << 24) | (tbl[%s] << 8);\n" % (q, q) +
            I + "out[%d] = out[%d] & (a | 0xFF00FF);\n" % (2 * k, 2 * k) + I + "out[%d] = out[%d] & (b | 0xFF00FF);\n" % (2 * k + 1, 2 * k + 1))
def rowpi2(p, k):
    q = "*(Uint8 *)%s++" % p
    return (I + "a = tbl[%s] << 24;\n" % q + I + "a |= tbl[%s] << 8;\n" % q + I + "b = tbl[%s] << 24;\n" % q + I + "b |= tbl[%s] << 8;\n" % q +
            I + "out[%d] = out[%d] & (a | 0xFF00FF);\n" % (2 * k, 2 * k) + I + "out[%d] = out[%d] & (b | 0xFF00FF);\n" % (2 * k + 1, 2 * k + 1))
INIT = I + "s1 = pitch - 4;\n" + I + "s2 = pitch - 4;\n" + I + "s3 = pitch - 4;\n"
def tile(first="s1 += (Sint32)src;\n", row=rowx, step=lambda v: I + "%s += 4;\n" % v, adv=lambda d, s: I + "%s += %s;\n" % (d, s),
         init=INIT, end=None):
    t = init + row1() + I + first
    vs = ["s1", "s2", "s3"]
    for k in range(1, 4):
        v = vs[k - 1]
        t += row(v, k)
        if step:
            t += step(v)
        if k < 3:
            t += adv(vs[k], v)
    if end is None:
        end = I + "s4 = pitch - 4;\n" + I + "s4 += s3;\n" + I + "src = (Uint8 *)(s4 - pitch * 4 + 4);\n"
    return t + end
def var(**kw):
    return _o1 + [(TILE, tile(**kw))]
REPL = {"o1": _o1, "same": var()}
REPL["first_rev"] = var(first="s1 = (Sint32)src + s1;\n")
REPL["first_rev2"] = var(first="s1 = s1 + (Sint32)src;\n")
REPL["pi"] = var(row=rowpi, step=None)
REPL["pi2"] = var(row=rowpi2, step=None)
REPL["pi_rev"] = var(row=rowpi, step=None, first="s1 = (Sint32)src + s1;\n")
REPL["inc4"] = var(step=lambda v: (I + "%s++;\n" % v) * 4)
REPL["eq4"] = var(step=lambda v: I + "%s = %s + 4;\n" % (v, v))
SCORE = ["fn_8040A0E0"]
REV = lambda d, s: I + "%s = %s + %s;\n" % (d, s, d)
REPL = {"pi": var(row=rowpi, step=None)}
REPL["pi_adv_rev"] = var(row=rowpi, step=None, adv=REV)
REPL["pi_all_rev"] = var(row=rowpi, step=None, adv=REV, first="s1 = (Sint32)src + s1;\n",
                         end=I + "s4 = pitch - 4;\n" + I + "s4 = s3 + s4;\n" + I + "src = (Uint8 *)(s4 - pitch * 4 + 4);\n")
REPL["pi_end_rev"] = var(row=rowpi, step=None,
                         end=I + "s4 = pitch - 4;\n" + I + "s4 = s3 + s4;\n" + I + "src = (Uint8 *)(s4 - pitch * 4 + 4);\n")
P0, P1 = "#pragma opt_propagation off\n", "#pragma opt_propagation reset\n"
FN = "void fn_8040A0E0(CftDst *dst, CftArg *arg, Uint8 *tbl) {\n"
FN_END = "        y++;\n    }\n}\n"
for k in list(REPL):
    REPL[k + "_np"] = REPL[k] + [(FN, P0 + FN), ("\n\n\n#pragma opt_dead_assignments off\n", "\n" + P1 + "\n\n#pragma opt_dead_assignments off\n")]
# Coordinator (wave 59, from R1): a use add propagation cannot fold (an AND) keeps a step as its own
# add; a dead `d = (Uint32)p & 1;` under opt_dead_assignments off costs no instruction.
DEAD = lambda v: I + "%s += 4;\n" % v + I + "d = (Uint32)%s & 1;\n" % v
DEADP = lambda v: (I + "%s += 4;\n" % v + "#pragma push\n#pragma opt_dead_assignments off\n" + I + "d = (Uint32)%s & 1;\n" % v
                   + "#pragma pop\n")
DECL_D = ("    Uint32 a, b;\n    width =", "    Uint32 a, b;\n    Uint32 d;\n    width =")
FNDA = (FN, "#pragma push\n#pragma opt_dead_assignments off\n" + FN)
FNDA_END = ("\n\n\n#pragma opt_dead_assignments off\n", "\n#pragma pop\n\n\n#pragma opt_dead_assignments off\n")
REPL = {}
REPL["dA"] = var(step=DEAD) + [DECL_D, FNDA, FNDA_END]
REPL["dB"] = var(step=DEADP) + [DECL_D]
REPL["dC"] = var(step=DEAD, adv=REV) + [DECL_D, FNDA, FNDA_END]
REPL["dD"] = var(step=DEAD, first="s1 = (Sint32)src + s1;\n") + [DECL_D, FNDA, FNDA_END]
# All adds written previous-row first (retail's operand order), post-increment rows, under pragma sets.
import itertools
PR = ["opt_propagation", "opt_lifetimes", "opt_loop_invariants", "opt_common_subs", "opt_dead_assignments"]
ENDR = I + "s4 = pitch - 4;\n" + I + "s4 = s3 + s4;\n" + I + "src = (Uint8 *)(s4 - pitch * 4 + 4);\n"
REPL = {}
for n in range(0, 3):
    for combo in itertools.combinations(PR, n):
        pre = "#pragma push\n" + "".join("#pragma %s off\n" % p for p in combo)
        nm = "R_" + "_".join(p[4:8] for p in combo)
        REPL[nm] = var(row=rowpi, step=None, adv=REV, first="s1 = (Sint32)src + s1;\n", end=ENDR) + [
            (FN, pre + FN), ("\n\n\n#pragma opt_dead_assignments off\n", "\n#pragma pop\n\n\n#pragma opt_dead_assignments off\n")]
# R_life (opt_lifetimes off) has retail's step/add structure exactly; a and b are then one web each
# (an mr per row). Rows with their own a, b.
def rowpiB(p, k):
    return I + "{\n" + I + "    Uint32 a, b;\n" + "".join("    " + l + "\n" for l in rowpi(p, k).splitlines()) + I + "}\n"
def row1B():
    return I + "{\n" + I + "    Uint32 a, b;\n" + "".join("    " + l + "\n" for l in row1().splitlines()) + I + "}\n"
def rowpiN(p, k):
    return rowpi(p, k).replace("a = ", "a%d = " % k).replace("(a |", "(a%d |" % k).replace("b = ", "b%d = " % k).replace("(b |", "(b%d |" % k)
LIFE = [(FN, "#pragma push\n#pragma opt_lifetimes off\n" + FN), ("\n\n\n#pragma opt_dead_assignments off\n", "\n#pragma pop\n\n\n#pragma opt_dead_assignments off\n")]
def varL(row=rowpiB, decl=None, r1=None, **kw):
    global row1
    r = var(row=row, step=None, adv=REV, first="s1 = (Sint32)src + s1;\n", end=ENDR, **kw) + LIFE
    if decl:
        r.append(("    Uint32 a, b;\n    width =", decl + "    width ="))
    return r
REPL = {}
REPL["L1"] = varL()
REPL["L3a"] = varL(row=rowpiN, decl="    Uint32 a, b;\n    Uint32 a1, b1, a2, b2, a3, b3;\n")
REPL["L3b"] = varL(row=rowpiN, decl="    Uint32 a1, b1, a2, b2, a3, b3;\n    Uint32 a, b;\n")
REPL["L3c"] = varL(row=rowpiN, decl="    Uint32 a, b;\n    Uint32 b3, a3, b2, a2, b1, a1;\n")
REPL["L3d"] = varL(row=rowpiN, decl="    Uint32 a, b, a1, a2, a3, b1, b2, b3;\n")
def row1S():
    return (I + "a = (tbl[*src++] << 24) | (tbl[*src++] << 8);\n" + I + "b = (tbl[*src++] << 24) | (tbl[*src++] << 8);\n" +
            I + "out[0] = out[0] & (a | 0xFF00FF);\n" + I + "out[1] = out[1] & (b | 0xFF00FF);\n")
def rowpi3(p, k):  # low byte first
    q = "*(Uint8 *)%s++" % p
    return (I + "a = tbl[%s] << 24;\n" % q + I + "a = a | (tbl[%s] << 8);\n" % q + I + "b = tbl[%s] << 24;\n" % q + I + "b = b | (tbl[%s] << 8);\n" % q +
            I + "out[%d] = out[%d] & (a | 0xFF00FF);\n" % (2 * k, 2 * k) + I + "out[%d] = out[%d] & (b | 0xFF00FF);\n" % (2 * k + 1, 2 * k + 1))
_row1 = row1
REPL = {}
REPL["M1"] = varL(row=rowpi2)
REPL["M3"] = varL(row=rowpi3)
row1 = row1S
REPL["M2"] = varL(row=rowpi2)
REPL["M4"] = varL(row=rowpi)
row1 = _row1
def blk(f):
    def g(p, k):
        return I + "{\n" + I + "    Uint32 a, b;\n" + "".join("    " + l + "\n" for l in f(p, k).splitlines()) + I + "}\n"
    return g
def named(f):
    def g(p, k):
        return f(p, k).replace("a = a |", "a%d = a%d |" % (k, k)).replace("b = b |", "b%d = b%d |" % (k, k)).replace(
            "a = ", "a%d = " % k).replace("a |=", "a%d |=" % k).replace("(a |", "(a%d |" % k).replace(
            "b = ", "b%d = " % k).replace("b |=", "b%d |=" % k).replace("(b |", "(b%d |" % k)
    return g
REPL = {}
REPL["N1"] = varL(row=blk(rowpi2))
REPL["N2"] = varL(row=named(rowpi2), decl="    Uint32 a, b;\n    Uint32 a1, b1, a2, b2, a3, b3;\n")
REPL["N3"] = varL(row=named(rowpi2), decl="    Uint32 a1, b1, a2, b2, a3, b3;\n    Uint32 a, b;\n")
REPL["N4"] = varL(row=named(rowpi), decl="    Uint32 a1, b1, a2, b2, a3, b3;\n    Uint32 a, b;\n")
row1 = row1S
REPL["N5"] = varL(row=blk(rowpi2))
REPL["N6"] = varL(row=named(rowpi2), decl="    Uint32 a1, b1, a2, b2, a3, b3;\n    Uint32 a, b;\n")
row1 = _row1
INITH = I + "s1 = pitch - 4;\n" + I + "s2 = s1;\n" + I + "s3 = s1;\n"
INITH2 = I + "s1 = pitch - 4;\n" + I + "s2 = s1;\n" + I + "s3 = s2;\n"
INITH3 = I + "s3 = pitch - 4;\n" + I + "s2 = s3;\n" + I + "s1 = s2;\n"
def wrapP(r, prs):
    if not prs:
        return r
    return r + [(FN, "#pragma push\n" + "".join("#pragma %s off\n" % p for p in prs) + FN),
                ("\n\n\n#pragma opt_dead_assignments off\n", "\n#pragma pop\n\n\n#pragma opt_dead_assignments off\n")]
REPL = {}
for ni, ini in [("i0", INIT), ("ih", INITH), ("ih2", INITH2), ("ih3", INITH3)]:
    for np_, prs in [("", []), ("_li", ["opt_loop_invariants"]), ("_pr", ["opt_propagation"]), ("_lipr", ["opt_loop_invariants", "opt_propagation"])]:
        REPL["H" + ni + np_] = wrapP(var(row=rowpi, step=None, adv=REV, first="s1 = (Sint32)src + s1;\n", end=ENDR, init=ini), prs)
def rowE(p, k):
    q = "*(Uint8 *)%s++" % p
    return (I + "out[%d] = out[%d] & ((tbl[%s] << 24) | (tbl[%s] << 8) | 0xFF00FF);\n" % (2 * k, 2 * k, q, q) +
            I + "out[%d] = out[%d] & ((tbl[%s] << 24) | (tbl[%s] << 8) | 0xFF00FF);\n" % (2 * k + 1, 2 * k + 1, q, q))
def rowE2(p, k):
    return (I + "out[%d] = out[%d] & ((tbl[((Uint8 *)%s)[0]] << 24) | (tbl[((Uint8 *)%s)[1]] << 8) | 0xFF00FF);\n" % (2 * k, 2 * k, p, p) +
            I + "out[%d] = out[%d] & ((tbl[((Uint8 *)%s)[2]] << 24) | (tbl[((Uint8 *)%s)[3]] << 8) | 0xFF00FF);\n" % (2 * k + 1, 2 * k + 1, p, p) +
            I + "%s += 4;\n" % p)
REPL = {}
REPL["E1"] = varL(row=rowE)
REPL["E2"] = varL(row=rowE2)
row1 = row1S
REPL["E3"] = varL(row=rowE)
row1 = _row1
def row1E():
    q = "*src++"
    return (I + "out[0] = out[0] & ((tbl[%s] << 24) | (tbl[%s] << 8) | 0xFF00FF);\n" % (q, q) +
            I + "out[1] = out[1] & ((tbl[%s] << 24) | (tbl[%s] << 8) | 0xFF00FF);\n" % (q, q))
def mixrow(forms):
    def g(p, k):
        return forms[k - 1](p, k)
    return g
REPL = {}
row1 = row1E
REPL["X1"] = varL(row=rowE)
row1 = _row1
REPL["X2"] = varL(row=mixrow([rowE, rowE2, rowE]))
REPL["X3"] = varL(row=mixrow([rowE2, rowE, rowE]))
REPL["X4"] = varL(row=mixrow([rowE, rowE, rowE2]))
def rowE2i(n):
    def g(p, k):
        return rowE2(p, k).replace(I + "%s += 4;\n" % p, (I + "%s++;\n" % p) * n)
    return g
def rowE2b(p, k):  # increments interleaved after each word
    return (I + "out[%d] = out[%d] & ((tbl[((Uint8 *)%s)[0]] << 24) | (tbl[((Uint8 *)%s)[1]] << 8) | 0xFF00FF);\n" % (2 * k, 2 * k, p, p) +
            I + "%s += 2;\n" % p +
            I + "out[%d] = out[%d] & ((tbl[((Uint8 *)%s)[0]] << 24) | (tbl[((Uint8 *)%s)[1]] << 8) | 0xFF00FF);\n" % (2 * k + 1, 2 * k + 1, p, p) +
            I + "%s += 2;\n" % p)
REPL = {}
REPL["Y1"] = varL(row=rowE2i(4))
REPL["Y2"] = varL(row=rowE2b)
REPL["N4"] = varL(row=named(rowpi), decl="    Uint32 a1, b1, a2, b2, a3, b3;\n    Uint32 a, b;\n")
REPL["L3a"] = varL(row=rowpiN, decl="    Uint32 a, b;\n    Uint32 a1, b1, a2, b2, a3, b3;\n")
REPL["M4"] = varL(row=rowpi)
