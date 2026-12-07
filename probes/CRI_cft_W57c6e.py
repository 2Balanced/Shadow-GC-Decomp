# Wave 57 (C6): fn_8040A0E0. Retail does not hoist pitch - 4 out of the block loop and recomputes it
# for row 4, as for a step variable assigned more than once in the loop. Shapes: step assigned
# before each row's advance (1..4 times, at various rows), one or distinct row pointers.
import os, itertools
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_8040A0E0(CftDst *dst, CftArg *arg, Uint8 *tbl) {\n"
a = SRC.index(H); e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
LOOP0 = F[F.index("        for (x = 0; x < bw; x++) {\n"):F.index("        src += pitch * 3 + (pitch - width);\n")]
DECL = ("    Sint32 x, skip, step;\n", "    Sint32 x, skip, step;\n    Uint8 *s1, *s2, *s3, *s4;\n")


def row(p, i):
    return ("            a = (tbl[%s[0]] << 24) | (tbl[%s[1]] << 8);\n"
            "            b = (tbl[%s[2]] << 24) | (tbl[%s[3]] << 8);\n"
            "            out[%d] = out[%d] & (a | 0xFF00FF);\n"
            "            out[%d] = out[%d] & (b | 0xFF00FF);\n" % (p, p, p, p, 2 * i, 2 * i, 2 * i + 1, 2 * i + 1))


def body(assign_at, ptrs, where):
    s = "        for (x = 0; x < bw; x++) {\n"
    ps = ["src", "s1", "s2", "s3", "s4"] if ptrs else ["src"] * 5
    for i in range(4):
        if i in assign_at and where == "top":
            s += "            step = pitch - 4;\n"
        s += row(ps[i], i)
        if i in assign_at and where == "adv":
            s += "            step = pitch - 4;\n"
        if ptrs:
            s += "            %s += 4;\n            %s = %s + step;\n" % (ps[i], ps[i + 1], ps[i])
        else:
            s += "            src += 4;\n            src += step;\n"
    s += "            src = %s - pitch * 4 + 4;\n            out += 16;\n        }\n" % ps[4]
    return s


REPL = {"base": []}
for sets in ((0, 1, 2, 3), (0, 3), (0, 2), (0, 1), (0, 1, 3), (0, 2, 3)):
    for ptrs in (0, 1):
        for where in ("top", "adv"):
            nm = "a%s%s%s" % ("".join(map(str, sets)), "p" if ptrs else "1", where[0])
            REPL[nm] = [(F, F.replace(LOOP0, body(sets, ptrs, where)).replace(*DECL))]
SCORE = ["fn_8040A0E0"]
