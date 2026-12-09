# Wave 62 (C6): fn_8040A0E0, building on wave 61's c3_w2_wh lead (probes/CRI_cft_W61c6a.py).
import os
import importlib.util
_spec = importlib.util.spec_from_file_location(
    "w61", os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cft_W61c6a.py"))
q = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(q)
p = q.p
SCORE = ["fn_8040A0E0"]
BASE = q.C3(q._t2, outer_while=True)   # c3_w2_wh
REPL = {}
REPL["base"] = BASE
# Round 1. (a) fn_8040A30C under opt_lifetimes off (its w and b are reused per row: one number
# each under opt_lifetimes); (b) wave 61's c3_aab_wh (rows 2-3 on w[0..1], row 4 on w[2..3]) with
# s4 written as w[0] (one web per element under lifetimes off: s4 shares rows 2-3's node, as
# retail's r26 does, and is numbered above row 4's elements).
L30A = ("#pragma opt_dead_assignments off\n/* Keys alpha from the Y bytes",
        "#pragma opt_dead_assignments off\n#pragma opt_lifetimes off\n/* Keys alpha from the Y bytes")
L30B = ("#pragma opt_dead_assignments reset\n/* Inverts", "#pragma opt_lifetimes reset\n#pragma opt_dead_assignments reset\n/* Inverts")
I = p.I
ENDW = lambda e: (I + "w[%d] = pitch - 4;\n" % e + I + "w[%d] = s3 + w[%d];\n" % (e, e) +
                  I + "src = (Uint8 *)(w[%d] - pitch * 4 + 4);\n" % e)


def S4W(text, e=0):
    return text.replace(p.ENDR, ENDW(e)).replace("    Sint32 s4;\n", "")


REPL["l30"] = BASE + [L30A, L30B]
_aab = q.C3(q._t4aab, outer_while=True)
REPL["aab_s4w0"] = [(_aab[0][0], S4W(_aab[0][1], 0)), _aab[1]]
REPL["aab_s4w1"] = [(_aab[0][0], S4W(_aab[0][1], 1)), _aab[1]]
REPL["aab_s4w0_l30"] = REPL["aab_s4w0"] + [L30A, L30B]
# Round 1 results: base 11 @108/@171; l30 11 but fn_8040A30C 55 rows, @102/@165 (lifetimes off
# there gives back 6 numbers but changes its code); aab_s4w0 / aab_s4w1 199 @112/@175: the
# unsigned element's `w[0] = pitch - 4` (a conversion of the long difference) is hoisted out of
# the loop as an invariant (addi r0,r12,-4 in the preheader).
# Round 2: the array's element type.
REPL = {}
for _ty in ("Sint32", "Uint32", "int", "long"):
    _t = _aab[0][1].replace("    unsigned int w[4];\n", "    %s w[4];\n" % _ty)
    REPL["aab_s4w0_%s" % _ty] = [(_aab[0][0], S4W(_t, 0)), _aab[1]]
    REPL["aab_%s" % _ty] = [(_aab[0][0], _t), _aab[1]]
# Round 2 results: aab_<type> 11 rows @110/@173 for every element type; aab_s4w0_Sint32/long 197
# @110/@173 (no hoist, but s4 sharing rows 2-3's element makes one node with both live ranges:
# autowant 78 of 85 wrong), Uint32/int 199 @112/@175 (hoisted). colsim on aab_int (build/t/cs*.py,
# relabel what-ifs): s4 at 54.5..57.5 gives 0 wrong; rows 2-3's elements anywhere in the declared
# band also 0 (s4 at 54.5); row 4's elements in the declared band (36.5) with s4 anywhere from
# 49.5 (declared first) also 0. Row 4's words as row-4 temporaries (130-150): 8-14 wrong.
# Round 3: number givebacks. pitch * 4 is a hoisted invariant (v51, one number): as a local
# declared first (top of the declared band, the same relative place) it is a first lifetime; and
# fn_8040A30C's w and b (reused per row, one number each) as separate variables per row, declared
# first in the order of their later lifetimes (b's group lowest, source order inside a group).
P4D = "    Sint32 p4;\n"
def P4(t, at="pitch"):
    t = t.replace("    Sint32 s3;\n", P4D + "    Sint32 s3;\n", 1).replace("s4 - pitch * 4 + 4", "s4 - p4 + 4")
    if at == "pitch":
        return t.replace("    pitch = (Sint32)dst->f0C;\n", "    pitch = (Sint32)dst->f0C;\n    p4 = pitch * 4;\n")
    return t.replace("    next = pitch * 3", "    p4 = pitch * 4;\n    next = pitch * 3")
F30 = p._SRC[p._SRC.index("void fn_8040A30C(const CftDst *dst, const CftArg *arg) {\n"):]
F30 = F30[:F30.index("\n}\n") + 3]
def split30(order="w4 w3 w2 b4 b3 b2"):
    vs = order.split()
    t = F30.replace("    Sint32 y;\n", "".join("    Uint32 %s;\n" % v for v in vs) + "    Sint32 y;\n", 1)
    parts = t.split("            w = *src;\n")
    out = parts[0] + "            w = *src;\n" + parts[1]
    for k in (2, 3, 4):
        r = parts[k]
        wn = "w%d" % k if "w%d" % k in vs else "w"
        bn = "b%d" % k if "b%d" % k in vs else "b"
        r = r.replace("(w ", "(%s " % wn).replace("(w << 16)", "(%s << 16)" % wn).replace("(w & ", "(%s & " % wn).replace(
            "(w >> 8)", "(%s >> 8)" % wn).replace("b = ", "%s = " % bn).replace("(b | ", "(%s | " % bn)
        out += "            %s = *src;\n" % wn + r
    return out
REPL = {}
_b = BASE[0][1]
REPL["p4_pitch"] = [(BASE[0][0], P4(_b, "pitch")), BASE[1]]
REPL["p4_next"] = [(BASE[0][0], P4(_b, "next")), BASE[1]]
REPL["s30"] = [(F30, split30())]
# Round 3 results: p4_pitch / p4_next 13 rows @106/@169 (two numbers back: the hoisted invariant
# and one more); the entry block's order is retail's now (slwi pitch * 4 before next's add), with
# pitch * 4 / skip's sum in r3 / r0 (retail r0 / r3). s30: fn_8040A30C still matches, @104/@167
# (four numbers back).
# Round 4: five elements (Sint32: the unsigned element hoists `w[k] = pitch - 4`): rows 2-3's two
# words, row 4's two words and s4 (numbered above row 4's), with p4.
AAB = q.C3(q._t4aab, outer_while=True)[0][1]
def E5(r23=(0, 1), r4=(3, 4), s4=2, ty="Sint32", n=5):
    t = AAB.replace("    unsigned int w[4];\n", "    %s w[%d];\n" % (ty, n)).replace("    Sint32 s4;\n", "")
    t = t.replace(p.ENDR, I + "w[S] = pitch - 4;\n" + I + "w[S] = s3 + w[S];\n" + I + "src = (Uint8 *)(w[S] - pitch * 4 + 4);\n")
    t = t.replace("w[0]", "w[A]").replace("w[1]", "w[B]").replace("w[2]", "w[C]").replace("w[3]", "w[D]")
    t = t.replace("w[A]", "w[%d]" % r23[0]).replace("w[B]", "w[%d]" % r23[1]).replace("w[C]", "w[%d]" % r4[0]).replace(
        "w[D]", "w[%d]" % r4[1]).replace("w[S]", "w[%d]" % s4)
    return P4(t, "next")
SIGP = (q.D + ";", q.SIG3 + ";")
REPL = {}
REPL["e5a"] = [(p.CUR, E5((0, 1), (3, 4), 2)), SIGP]
REPL["e5b"] = [(p.CUR, E5((1, 2), (3, 4), 0)), SIGP]
REPL["e5c"] = [(p.CUR, E5((0, 2), (3, 4), 1)), SIGP]
# Round 4 results: e5a/e5b/e5c 11 rows @111/@174 (P4 not applied: its replacement missed the
# element spelling). alloctrace: the elements are numbered by first use, the first used highest
# (w[0] v56, w[1] v55, row 4's v54/v53, s4's element last used v52), not by index.
# Round 5: s4's element assigned before row 4's words (retail's subi r26 is row 4's second
# instruction), p4 applied; fn_8040A30C split partly (w only / b only).
def E5b(r23=(0, 1), r4=(3, 4), s4=2, ty="Sint32", n=5, p4=True):
    t = E5(r23, r4, s4, ty, n)
    sv = "w[%d]" % s4
    init = I + "%s = pitch - 4;\n" % sv
    t = t.replace(init, "")
    first4 = I + "w[%d] = tbl[*(Uint8 *)s3++] << 24;\n" % r4[0]
    t = t.replace(first4, init + first4)
    if p4:
        t = t.replace("%s - pitch * 4 + 4" % sv, "%s - p4 + 4" % sv)
    return t
REPL = {}
REPL["e5d"] = [(p.CUR, E5b()), SIGP]
REPL["e5d_s30"] = [(p.CUR, E5b()), SIGP, (F30, split30())]
REPL["s30w"] = [(F30, split30("w4 w3 w2"))]
REPL["s30b"] = [(F30, split30("b4 b3 b2"))]
# Round 5 results: e5d 5 rows @109/@172 (s4's element now above row 4's: rows 2-4 and s4 are
# retail's; left: pitch * 4 (p4, v49) r3 and skip's sum / skip * 64 (v50, hoisted) r0, retail r0 /
# r3: autowant --colsim: p4 above v50 (50.5..132.5) or v50 at 48.5, i.e. skip * 64 a declared local
# right below p4); e5d_s30 5 @105/@168; s30w (fn_8040A30C's w split) @105, still matching; s30b
# (b split) @107, still matching.
# Round 6: skip * 64 as a declared local below p4 (a byte stride for out).
def SK(t, mode="sk"):
    if mode == "sk":
        t = t.replace(P4D, P4D + "    Sint32 sk;\n", 1)
        t = t.replace("    next = pitch * 3 + (pitch - width);\n", "    next = pitch * 3 + (pitch - width);\n    sk = skip * 64;\n")
        return t.replace("        out += skip * 16;\n", "        out = (Uint32 *)((Uint8 *)out + sk);\n")
    t = t.replace(P4D, P4D + "    Sint32 skip;\n", 1).replace("    Sint32 x, skip;\n", "    Sint32 x;\n")
    t = t.replace("    skip = ((Sint32)arg->f0C - width) / 4;\n", "    skip = ((Sint32)arg->f0C - width) / 4 * 64;\n")
    return t.replace("        out += skip * 16;\n", "        out = (Uint32 *)((Uint8 *)out + skip);\n")
REPL = {}
REPL["e5d_sk"] = [(p.CUR, SK(E5b(), "sk")), SIGP]
REPL["e5d_skip"] = [(p.CUR, SK(E5b(), "skip")), SIGP]
# Round 6 results: e5d_sk 0 rows, e5d_skip 0 rows, both @108/@171 with every function of the unit
# matching. APPLIED: e5d_skip (one local fewer than e5d_sk: skip itself holds the byte stride),
# with p4 named pitch4; CRI/cft flipped to Matching, main.dol OK (1398/1401 files linked).
# Bands in the match (alloctrace on src): parameters 32-34; declared locals 35-50 (pitch4 v50 r0
# highest, skip v49 r3 next); no hoisted invariant left; the elements numbered by first use, the
# first used highest: rows 2-3's v55/v54 (r26), row 4's step v53 (r26), row 4's words v52/v51
# (r27); back-end temporaries from v56 in code order.
# Note: these rounds replace text of the wave 61 source (non-const prototype); against the matched
# source the prototype anchor is gone, so they replay only on that older copy of src/CRI/cft.c.
