"""cftcnv wave 61 (C5): the LEAD for fn_8040977C, re-applicable by name: `loops48` turns the
applied form (wave 60's named asm registers and GQR word through c, plus arg->f00 through p;
165 rows, W61C5g n_c_p) back into W61C5d's s0m_sk_p, 48 rows, text-identical to what was in src:
every GPR of the asm body a register variable (t8..t25 placeholders after retail's registers, in
W59C5s's order), the GQR word stored to and reloaded from the static itself (no c), skip holding
the * 16, and two CONTRIVED empty loops `for (k = 0; k < 1; k++) {}`, kept out of src because the
function does not match yet:
  - at the head of the inner loop body: no code, but a new pcode block with the loop weight, which
    makes zero (the dcbz index, a rematerialisable li, spill cost 15 otherwise) cost 1023, so it
    stays in r29 instead of being the first spill (W61C5d: 209 without it, 50 with it);
  - between the asm statements after ps_merge11 f1, f0, f3: splits the block, and the forward
    peephole merges shift pairs only inside one block, so retail's extrwi/clrlwi + slwi pairs stay
    (W61C5c: 166 to 153 on the named form).
Without both loops the same variables give 208 (t_nl) and the named form 193 (n_nl): W61C5g.
`noloops` is loops48 with the loops and k taken out (= W61C5g t_nl, 208)."""
import os, re
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cftcnv.c"), newline="").read().replace("\r\n", "\n")
SCORE = ["fn_8040977C"]
a = SRC.index("void fn_8040977C(CftDst *dst, CftArg *arg) {\n")
e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
def tx(s, pairs):
    for o, n in pairs:
        assert s.count(o) == 1, o
        s = s.replace(o, n)
    return s
NAMED = """    register Uint32 *out0;
    register Uint32 *out1;
    register Uint32 *ys;
    register Uint16 *pu0;
    register Uint16 *pv0;
    register Uint16 *pu1;
    register Uint16 *pv1;
    register Uint16 *u;
    register Uint16 *v;
    register Float32 *ytab;
    register Float32 *crr;
    register Float32 *cbb;
    register Float32 *crg;
    register Float32 *cbg;
    register Sint32 ystr;
    register Sint32 ystr2;
    register Sint32 zero;
    register Sint32 y;
    register Uint32 g, q, g2;
    register Float32 alpha;
"""
TDECL = "".join("    register %s%s;\n" % t for t in [
    ("Sint32 ", "ystr2"), ("Sint32 ", "ystr"), ("Float32 *", "cbg"), ("Float32 *", "crg"), ("Float32 *", "cbb"),
    ("Sint32 ", "t8"), ("Float32 *", "crr"), ("Sint32 ", "t10"), ("Float32 *", "ytab"), ("Sint32 ", "t12"),
    ("Uint32 *", "out0"), ("Uint32 *", "out1"), ("Sint32 ", "zero"), ("Uint32 *", "ys"), ("Uint16 *", "pu0"),
    ("Uint16 *", "pv0"), ("Sint32 ", "t25"), ("Sint32 ", "t24"), ("Sint32 ", "t23"), ("Sint32 ", "y"),
    ("Uint16 *", "u"), ("Uint16 *", "v"), ("Uint16 *", "pu1"), ("Uint16 *", "pv1"), ("Sint32 ", "t17"),
    ("Sint32 ", "t16"), ("Sint32 ", "t15"), ("Uint32 ", "g"), ("Uint32 ", "q"), ("Uint32 ", "g2"),
    ("Float32 ", "alpha")])
HEADLOOP = """            /* Contrived, not the original's code: an empty loop compiles to nothing, so the
             * output is unchanged by it, but it starts a new pcode block whose loop weight
             * makes zero (the dcbz index) too costly to spill, so it stays in r29. */
            for (k = 0; k < 1; k++) {}
"""
MIDLOOP = """            /* Contrived, not the original's code: compiles to nothing, but splits the pcode
             * block, and the forward peephole merges shift pairs only inside one block, so
             * retail's extrwi/clrlwi + slwi pairs on either side stay unmerged. */
            for (k = 0; k < 1; k++) {}
"""
# applied form -> named form without c, with skip * 16 (W61C5g's N_NL)
N = tx(F, [("    Uint32 *c;\n", ""),
           ("    c = &lbl_805DEFA0;\n    alpha = 255.0f;\n    asm {\n        mfspr g, GQR4\n    }\n    *c = g;\n",
            "    alpha = 255.0f;\n    asm {\n        mfspr g, GQR4\n    }\n    lbl_805DEFA0 = g;\n"),
           ("    g2 = *c;\n", "    g2 = lbl_805DEFA0;\n"),
           ("    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4;\n", "    skip = ((Sint32)arg->f0C - (Sint32)dst->f0C) / 4 * 16;\n"),
           ("        out0 += skip * 16;\n        out1 += skip * 16;\n", "        out0 += skip;\n        out1 += skip;\n")])
D0 = N.index(NAMED)
NOLOOPS = N[:D0] + TDECL + re.sub(r"\br(8|10|12|15|16|17|23|24|25)\b", r"t\1", N[D0 + len(NAMED):])
LOOPS48 = tx(NOLOOPS, [("    Sint32 bw, bh, x, skip;\n", "    Sint32 bw, bh, x, skip, k;\n"),
                       ("        for (x = 0; x < bw; x++) {\n            asm {\n",
                        "        for (x = 0; x < bw; x++) {\n" + HEADLOOP + "            asm {\n"),
                       ("                ps_merge11 f1, f0, f3\n                slwi t12, t10, 2\n",
                        "                ps_merge11 f1, f0, f3\n            }\n" + MIDLOOP + "            asm {\n                slwi t12, t10, 2\n")])
REPL = {"base": [], "loops48": [(F, LOOPS48)], "noloops": [(F, NOLOOPS)]}
# Results (rows, pprobe): base 165 (the applied form), loops48 48, noloops 208 (= W61C5g t_nl).
