import re
SYMBOLS = {}
BODIES = {}
SCORE = ["fn_8040A30C"]
src = open("src/CRI/cft.c", "rb").read().decode().replace("\r\n", "\n")
a = src.index("void fn_8040A30C(CftDst *dst, CftArg *arg, Uint8 *tbl) {"); e = src.index("\n}\n", a) + 3
F = src[a:e]
rows = F[F.index("            w = *src;\n"):F.index("            src = src - pw * 4 + 1;\n")]
loop = ("            for (r = 0; r < 4; r++) {\n                w = *src;\n                src += pw;\n                b = ((w << 16) & 0xFF000000) | ((w & 0xFF) << 8);\n"
        "                out[r * 2] = out[r * 2] & ((w & 0xFF000000) | ((w >> 8) & 0xFF00) | 0xFF00FF);\n                out[r * 2 + 1] = out[r * 2 + 1] & (b | 0xFF00FF);\n            }\n")
REPL = {}
REPL["rloop"] = [(rows, loop)]
REPL["nopw"] = [("    pw = pitch / 4;\n", ""), ("    Uint32 pw;\n", "")] + [("pw", "(pitch / 4)")] 
REPL["spitch"] = [("    Uint32 pitch;\n", "    Sint32 pitch;\n"), ("(Uint32)dst->f0C", "(Sint32)dst->f0C"), ("    pw = pitch / 4;\n", "    pw = (Uint32)pitch / 4;\n")]
INIT = F[F.index("    bw = "):F.index("    for (y = 0")]
lines = INIT.splitlines(True)
import itertools
for i, perm in enumerate([(0, 1, 2, 3, 4, 5, 6)[::-1], (5, 6, 0, 1, 2, 3, 4), (2, 3, 0, 1, 4, 5, 6), (0, 4, 1, 2, 3, 5, 6), (0, 1, 4, 2, 3, 5, 6), (0, 1, 5, 6, 2, 3, 4)]):
    REPL["init%d" % i] = [(INIT, "".join(lines[k] for k in perm))]
REPL["inity"] = [(INIT, "    y = 0;\n" + INIT), ("    for (y = 0;", "    for (;")]
G = F.replace("    pw = pitch / 4;\n", "").replace("    Uint32 pw;\n", "")
REPL = {}
REPL["nopw"] = [(F, re.sub(r"\bpw\b", "(pitch / 4)", G))]
REPL["nopw2"] = [(F, re.sub(r"\bpw\b", "(pitch >> 2)", G))]
REPL["nopitch"] = [(F, re.sub(r"\bpw\b", "((Uint32)dst->f0C / 4)", G).replace("    pitch = (Uint32)dst->f0C;\n", "").replace("    Uint32 pitch;\n", ""))]
REPL["sbw"] = [("    bw = (Sint32)arg->f04 / 4;\n", "    bw = (Sint32)arg->f04 >> 2;\n")]
REPL["uns"] = [("    Sint32 bw;\n    Sint32 bh;\n", "    Uint32 bw;\n    Uint32 bh;\n")]
REPL["w0"] = [("    Sint32 x, r, skip;\n", "    Sint32 x, skip;\n")]
