# Wave 57 (C6): fn_8040A0E0. alloctrace shows ours walks one node (v41) through the rows; retail
# has a node per row pointer (r6, r31, r7, r4, r26). Shapes: distinct row pointer variables, a
# per-row inline returning the next row's pointer, the step as variable/expression/inline param.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_8040A0E0(CftDst *dst, CftArg *arg, Uint8 *tbl) {\n"
a = SRC.index(H); e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
LOOP0 = F[F.index("        for (x = 0; x < bw; x++) {\n"):F.index("        src += pitch * 3 + (pitch - width);\n")]


def row(p, i, adv):
    return ("            a = (tbl[%s[0]] << 24) | (tbl[%s[1]] << 8);\n"
            "            b = (tbl[%s[2]] << 24) | (tbl[%s[3]] << 8);\n"
            "            out[%d] = out[%d] & (a | 0xFF00FF);\n"
            "            out[%d] = out[%d] & (b | 0xFF00FF);\n" % (p, p, p, p, 2 * i, 2 * i, 2 * i + 1, 2 * i + 1)) + adv


def dist(stepf, pre):
    s = "        for (x = 0; x < bw; x++) {\n" + pre
    ps = ["src", "s1", "s2", "s3", "s4"]
    for i in range(4):
        s += row(ps[i], i, "            %s += 4;\n            %s = %s + %s;\n" % (ps[i], ps[i + 1], ps[i], stepf(i)))
    s += "            src = s4 - pitch * 4 + 4;\n            out += 16;\n        }\n"
    return s


DECL = ("    Sint32 x, skip, step;\n", "    Sint32 x, skip, step;\n    Uint8 *s1, *s2, *s3, *s4;\n")
REPL = {"base": []}
REPL["dv"] = [(F, F.replace(LOOP0, dist(lambda i: "step", "            step = pitch - 4;\n")).replace(*DECL))]
REPL["de"] = [(F, F.replace(LOOP0, dist(lambda i: "(pitch - 4)", "")).replace(*DECL))]
REPL["dvo"] = [(F, F.replace(LOOP0, dist(lambda i: "step", "")).replace(*DECL).replace("    out = arg->f00;\n", "    step = pitch - 4;\n    out = arg->f00;\n"))]

# per-row inline returning the next row pointer
INL = """static inline Uint8 *cft_row(Uint32 *o, Uint8 *s, Uint8 *tbl, Sint32 step) {
    Uint32 a, b;
    a = (tbl[s[0]] << 24) | (tbl[s[1]] << 8);
    b = (tbl[s[2]] << 24) | (tbl[s[3]] << 8);
    o[0] = o[0] & (a | 0xFF00FF);
    o[1] = o[1] & (b | 0xFF00FF);
    s += 4;
    %s
}

"""
RET = {"r": "return s + step;", "w": "s += step;\n    return s;", "t": "step += 0;\n    return s + step;"}


def inl(argf, ptrs, pre=""):
    s = "        for (x = 0; x < bw; x++) {\n" + pre
    if ptrs:
        ps = ["src", "s1", "s2", "s3", "s4"]
        for i in range(4):
            s += "            %s = cft_row(out + %d, %s, tbl, %s);\n" % (ps[i + 1], 2 * i, ps[i], argf(i))
        s += "            src = s4 - pitch * 4 + 4;\n"
    else:
        for i in range(4):
            s += "            src = cft_row(out + %d, src, tbl, %s);\n" % (2 * i, argf(i))
        s += "            src = src - pitch * 4 + 4;\n"
    s += "            out += 16;\n        }\n"
    return s


for rn, rt in RET.items():
    for an, (af, pre) in {"e": (lambda i: "pitch - 4", ""), "v": (lambda i: "step", "            step = pitch - 4;\n")}.items():
        for pn, ptrs in (("p", 1), ("1", 0)):
            REPL["i" + rn + an + pn] = [(F, INL % rt + F.replace(LOOP0, inl(af, ptrs, pre)).replace(*DECL))]
SCORE = ["fn_8040A0E0"]
