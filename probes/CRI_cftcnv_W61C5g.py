"""cftcnv wave 61 (C5), follow-up: fn_8040977C without the two empty k loops (contrived forms go
into src only when they reach a match).  Built on the src with W61C5d's s0m_sk_p (48 rows, the
loop form) applied; each variant takes the loops and k out.  t_nl keeps every block GPR a
register variable; n_nl goes back to the named asm registers (r8, r10, r12, r15..r17, r23..r25)
with the direct static GQR word, skip holding the * 16 and p."""
import os, re
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cftcnv.c"), newline="").read().replace("\r\n", "\n")
SCORE = ["fn_8040977C"]
a = SRC.index("void fn_8040977C(CftDst *dst, CftArg *arg) {\n")
e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
H0 = F.index("            /* Contrived, not the original's code: an empty loop compiles to nothing")
H1 = F.index("            for (k = 0; k < 1; k++) {}\n", H0) + len("            for (k = 0; k < 1; k++) {}\n")
M0 = F.index("            }\n            /* Contrived, not the original's code: compiles to nothing, but splits")
M1 = F.index("            asm {\n", M0) + len("            asm {\n")
NL = F[:H0] + F[H1:M0] + F[M1:]
NL = NL.replace("    Sint32 bw, bh, x, skip, k;\n", "    Sint32 bw, bh, x, skip;\n")
assert "k++" not in NL and ", k;" not in NL
D0 = NL.index("    register Sint32 ystr2;\n")
D1 = NL.index("    register Float32 alpha;\n") + len("    register Float32 alpha;\n")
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
N_NL = NL[:D0] + NAMED + re.sub(r"\bt(8|10|12|15|16|17|23|24|25)\b", r"r\1", NL[D1:])
REPL = {"base": [], "t_nl": [(F, NL)], "n_nl": [(F, N_NL)]}
# the named form with the GQR word through c again (wave 60's form), with or without skip * 16 and p
def tx(s, pairs):
    for o, n in pairs:
        assert o in s, o
        s = s.replace(o, n)
    return s
C = [("    Sint32 bw, bh, x, skip;\n    Uint32 ypw, cpw;\n", "    Uint32 *c;\n    Sint32 bw, bh, x, skip;\n    Uint32 ypw, cpw;\n"),
     ("    alpha = 255.0f;\n    asm {\n        mfspr g, GQR4\n    }\n    lbl_805DEFA0 = g;\n",
      "    c = &lbl_805DEFA0;\n    alpha = 255.0f;\n    asm {\n        mfspr g, GQR4\n    }\n    *c = g;\n"),
     ("    g2 = lbl_805DEFA0;\n", "    g2 = *c;\n")]
NOSK = [(" / 4 * 16;\n", " / 4;\n"), ("        out0 += skip;\n        out1 += skip;\n", "        out0 += skip * 16;\n        out1 += skip * 16;\n")]
NOP = [("    Uint32 *p;\n", ""), ("    p = arg->f00;\n    out0 = p;\n", "    out0 = arg->f00;\n"), ("    out1 = p + 8;\n", "    out1 = out0 + 8;\n")]
N_C = tx(N_NL, C + NOSK + NOP)       # wave 60's function, text-identical (checked offline), 166 rows
REPL["n_c_sk"] = [(F, tx(N_NL, C + NOP))]
REPL["n_c_p"] = [(F, tx(N_NL, C + NOSK))]
REPL["n_c_sk_p"] = [(F, tx(N_NL, C))]
# Results (rows, pprobe; base 48 = the loop form then in src): t_nl 208, n_nl 193, n_c_sk 193,
# n_c_p 165 (APPLIED: the best without the loops), n_c_sk_p 194.  Without the block split the
# direct static GQR word and skip * 16 cost rows; p alone gains 1 on wave 60's 166.  This table
# anchors on the loop form: to re-run it, apply W61C5h's loops48 first.
