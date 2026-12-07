# Wave 57 (C6): fn_8040A0E0, mechanism test for retail's step copies: four variables set to
# pitch - 4 (the first three before any is redefined, so CSE turns two of them into copies; the
# fourth after, so it is recomputed), each then redefined as the next row's pointer. ib (d += p, a
# compound assignment) gives retail's subi/mr/mr ... subi and its register pairs; d = p + d (ia) is
# forward-substituted and hoisted. Here: where the +4 goes.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_8040A0E0(CftDst *dst, CftArg *arg, Uint8 *tbl) {\n"
a = SRC.index(H); e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
LOOP0 = F[F.index("        for (x = 0; x < bw; x++) {\n"):F.index("        src += pitch * 3 + (pitch - width);\n")]


def row(p, i):
    return ("            a = (tbl[%s[0]] << 24) | (tbl[%s[1]] << 8);\n"
            "            b = (tbl[%s[2]] << 24) | (tbl[%s[3]] << 8);\n"
            "            out[%d] = out[%d] & (a | 0xFF00FF);\n"
            "            out[%d] = out[%d] & (b | 0xFF00FF);\n" % (p, p, p, p, 2 * i, 2 * i, 2 * i + 1, 2 * i + 1))


def vint(adv, last="            src = (Uint8 *)d4 - pitch * 4 + 4;\n"):
    s = "        for (x = 0; x < bw; x++) {\n"
    s += "            d1 = pitch - 4;\n            d2 = pitch - 4;\n            d3 = pitch - 4;\n"
    vs = ["(Sint32)src", "d1", "d2", "d3", "d4"]
    for i in range(4):
        s += row("src" if i == 0 else "((Uint8 *)%s)" % vs[i], i)
        if i == 3:
            s += "            d4 = pitch - 4;\n"
        s += adv(vs[i], vs[i + 1], i)
    s += last + "            out += 16;\n        }\n"
    return s


DECL = ("    Sint32 x, skip, step;\n", "    Sint32 x, skip, step;\n    Sint32 d1, d2, d3, d4;\n")
ADV = {
    "ib": lambda c, n, i: ("            src += 4;\n" if i == 0 else "            %s += 4;\n" % c) + "            %s += %s;\n" % (n, c),
    "p4": lambda c, n, i: "            %s += %s + 4;\n" % (n, c),
    "p4b": lambda c, n, i: "            %s += (%s + 4);\n" % (n, c),
    "4p": lambda c, n, i: "            %s += 4 + %s;\n" % (n, c),
    "emb": lambda c, n, i: "            %s += (Sint32)(%s += 4);\n" % (n, "src" if i == 0 else c),
    "pre": lambda c, n, i: ("            src += 4;\n" if i == 0 else "            %s += 4;\n" % c) + "            %s = %s + %s;\n" % (n, c, n),
}
REPL = {"base": []}
for k, f in ADV.items():
    REPL[k] = [(F, F.replace(LOOP0, vint(f)).replace(*DECL))]
SCORE = ["fn_8040A0E0"]
