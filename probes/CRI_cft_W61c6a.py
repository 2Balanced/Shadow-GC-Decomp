# Wave 61 (C6): fn_8040A0E0. The table as const (const Uint8 *tbl, prototype and definition) on the
# wave 60 forms. build/t's scheduler replay (tools/schedsim.py's model, pass 0 then pass 1 with
# retail's registers) reproduces retail's block of rows 1-3 exactly only when the table's byte loads
# (lbzx) do not alias the out[] stores: with every load aliasing every store the best input order is
# 2 rows off (row 1's mr r25,r28 after the lbz of byte 2), with the table loads unaliased it is 0.
import os
import importlib.util
_spec = importlib.util.spec_from_file_location(
    "w60", os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cft_W60c6a.py"))
p = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(p)
D = "void fn_8040A0E0(CftDst *dst, CftArg *arg, Uint8 *tbl)"
C = "void fn_8040A0E0(CftDst *dst, CftArg *arg, const Uint8 *tbl)"


def RC(text):
    """the function text with the table const, plus the prototype"""
    return [(p.CUR, text.replace(D, C)), (D + ";", C + ";")]


SCORE = ["fn_8040A0E0"]
REPL = {}
REPL["ct_cur"] = RC(p.CUR)
REPL["ct_life"] = RC(p.fn(p.tile(**p.LIFE), prag=["opt_lifetimes"]))
REPL["ct_a4pi"] = RC(p.fn(p.tileA(p.ABA, p.wPI), decl=p.W4, prag=["opt_lifetimes"]))
REPL["ct_a4pi_b3"] = RC(p.fn(p.tileA(p.ABA, p.wPI, before=(3,)), decl=p.W4, prag=["opt_lifetimes"]))
REPL["ct_a4pi_aab"] = RC(p.fn(p.tileA([(0, 1), (0, 1), (2, 3)], p.wPI), decl=p.W4, prag=["opt_lifetimes"]))
REPL["ct_a4pi_aab_b3"] = RC(p.fn(p.tileA([(0, 1), (0, 1), (2, 3)], p.wPI, before=(3,)), decl=p.W4, prag=["opt_lifetimes"]))
REPL["ct_a4_r1w"] = RC(p.fn(p.tileW(p.P4, p.R1A), decl=p.DW, prag=["opt_lifetimes"], helpers=p.MWORD))
REPL["ct_a4pi_b3_r1w"] = RC(p.fn(p.tileAW(p.P4, p.wPI, p.R1A, before=(3,)), decl=p.DW, prag=["opt_lifetimes"]))
# Round 1 results (pprobe rows; numbers checked below for the best):
# ct_cur 116; ct_life 134; ct_a4pi 64; ct_a4pi_b3 19; ct_a4pi_aab 64; ct_a4pi_aab_b3 19; ct_a4_r1w 121;
# ct_a4pi_b3_r1w 36.  ct_a4pi_b3 / ct_a4pi_aab_b3 (same code): rows 1-3 and the loop control are
# retail's; left: the entry block's order (stmw before lwz r10,4(r4) here; retail loads first: in
# pass 1 every load through dst/arg waits 9 cycles behind the stmw, an alias edge) and row 4's two
# registers swapped (s4's pitch - 4 r27 / words r26; retail r26 / r27).
# Round 2: the entry block. fn_8040A30C already takes const CftDst * / const CftArg *.
for _nm, _sig in [("ccc", "void fn_8040A0E0(const CftDst *dst, const CftArg *arg, const Uint8 *tbl)"),
                  ("cdt", "void fn_8040A0E0(const CftDst *dst, CftArg *arg, const Uint8 *tbl)"),
                  ("cat", "void fn_8040A0E0(CftDst *dst, const CftArg *arg, const Uint8 *tbl)")]:
    _t = p.fn(p.tileA(p.ABA, p.wPI, before=(3,)), decl=p.W4, prag=["opt_lifetimes"])
    REPL["%s_a4pi_b3" % _nm] = [(p.CUR, _t.replace(D, _sig)), (D + ";", _sig + ";")]
# Round 2 results: ccc_a4pi_b3 11 rows (entry block retail's but for add r30 / slwi r0 swapped at
# rows 18-19; row 4's two registers swapped); cdt_a4pi_b3 19; cat_a4pi_b3 20. Numbers: every const
# parameter costs one (ct_*: @109/@172, cdt/cat @110/@173, ccc @111/@174; retail @108/@171).
# Round 3: count-neutral forms of ccc (3 numbers back): the words of rows 2-4 in two elements
# (w[2], -2) and the outer loop as a while (-1, the wave 59 finding); the row-end term `next`
# assigned in the outer loop (pass 0 then gets it after the hoisted pitch * 4: schedsim --order on
# the preheader block gives retail's rows 18-19).
SIG3 = "void fn_8040A0E0(const CftDst *dst, const CftArg *arg, const Uint8 *tbl)"
NEXT = "    next = pitch * 3 + (pitch - width);\n"
OUTF = "    for (y = 0; y < bh; y++) {\n"
OUTW = "    y = 0;\n    while (y < bh) {\n"
END1 = "        src += next;\n        out += skip * 16;\n    }\n"
END1W = "        src += next;\n        out += skip * 16;\n        y++;\n    }\n"


def C3(text, outer_while=False, next_at=None):
    t = text.replace(D, SIG3)
    if outer_while:
        t = t.replace(OUTF, OUTW).replace(END1, END1W)
    if next_at == "end":
        t = t.replace(NEXT, "").replace("        src += next;\n", "        next = pitch * 3 + (pitch - width);\n        src += next;\n")
    elif next_at == "top":
        t = t.replace(NEXT, "").replace("        x = 0;\n", "        next = pitch * 3 + (pitch - width);\n        x = 0;\n")
    return [(p.CUR, t), (D + ";", SIG3 + ";")]


W2 = p.DECL + "    unsigned int w[2];\n"
P0 = [(0, 1), (0, 1), (0, 1)]
_t2 = p.fn(p.tileA(P0, p.wPI, before=(3,)), decl=W2, prag=["opt_lifetimes"])
_t4 = p.fn(p.tileA(p.ABA, p.wPI, before=(3,)), decl=p.W4, prag=["opt_lifetimes"])
REPL = {}
REPL["c3_w2"] = C3(_t2)
REPL["c3_w2_wh"] = C3(_t2, outer_while=True)
REPL["c3_w2_wh_ne"] = C3(_t2, outer_while=True, next_at="end")
REPL["c3_w2_wh_nt"] = C3(_t2, outer_while=True, next_at="top")
REPL["c3_w4_ne"] = C3(_t4, next_at="end")
# Round 3 results: c3_w2 11 @109/@171+1; c3_w2_wh 11 rows at retail's @108/@171 (left: rows 18-19,
# and s4's pitch - 4 r27 / row 4's words r26 where retail has r26 / r27: autowant --colsim, one
# node wrong, v39 = s4; with rows 2-4 sharing two elements the row-4 words cannot differ from rows
# 2-3's r26, so row 4 needs elements of its own); c3_w2_wh_ne / c3_w2_wh_nt / c3_w4_ne 185 (`next`
# assigned in the outer loop: every register moves).
_t4aab = p.fn(p.tileA([(0, 1), (0, 1), (2, 3)], p.wPI, before=(3,)), decl=p.W4, prag=["opt_lifetimes"])
REPL = {}
REPL["c3_aab_wh"] = C3(_t4aab, outer_while=True)
# Round 4 result: c3_aab_wh 11 rows @110/@173 (rows 2-3 on w[0..1], row 4 on w[2..3]): row 4's
# words are now their own nodes and autowant --colsim names one change for all of row 4: s4 (v39,
# declared band) numbered between the row-4 elements (v53/v54) and row 1's first temporaries
# (54.5..74.5). The bands here (alloctrace --ir): parameters 32-34, declared locals 35-49 (b a
# skip/x width s4 next s1 out pitch bh bw y s2 src s3), hoisted invariants 50-51 (skip * 64,
# pitch * 4), the array's elements 53-56 (w[0] highest), back-end temporaries from 57 in code
# order. colsim (build/t/cs.py, relabel what-ifs on this graph): s4 as a back-end temporary of
# block B (75 and up) gives r28-r31, not r26; pitch * 4 as a declared local (to put its slwi ahead
# of `next`) moves 40-50 values. So s4 must be an array element numbered above row 4's (e.g. in
# w[0] beside rows 2-3's words, all r26 in retail), and every element costs a number: no
# lifetimes-off form has room (lifetimes off -4, const parameters +3, outer while -1, so two
# elements at retail's count, while retail's colours need four word nodes and s4 above them).
# Rows 18-19 (entry block, add r30 before slwi r0 here): build/t/pre.py simulates the preheader's
# pass 0 and the entry block's pass 1 and needs next's add (or its whole chain) after the hoisted
# pitch * 4 in the pass-0 input. `next` assigned in the outer loop (c3_w2_wh_ne/nt) gives exactly
# that input order (pitch * 4, then mulli/subf/add, then skip's chain) but the sum becomes a hoisted
# temporary (v50) and `next` leaves the declared band (every later local one lower: 185 rows);
# colsim would need that temporary numbered just above the parameters.
# Best (not applied, contrived: pragma round the function and the word array): c3_w2_wh, 11 rows,
# 139 instructions as retail, @108/@171 exactly.
