import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_8040A0E0(CftDst *dst, CftArg *arg, Uint8 *tbl) {\n"
a = SRC.index(H); e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
I0 = F[F.index("        for (x = 0; x < bw; x++) {\n"):F.index("            src = src - pitch * 4 + 4;\n")]
ROW = """            a = (tbl[src[0]] << 24) | (tbl[src[1]] << 8);
            b = (tbl[src[2]] << 24) | (tbl[src[3]] << 8);
            out[%s] = out[%s] & (a | 0xFF00FF);
            out[%s] = out[%s] & (b | 0xFF00FF);
            src += 4;
            src += step;
"""
def loop(stepin, idx, inc):
    s = "        for (x = 0; x < bw; x++) {\n"
    if not stepin: s += "            step = pitch - 4;\n"
    s += "            for (k = 0; k < 4; k++) {\n"
    if stepin: s += "                step = pitch - 4;\n"
    r = ROW.replace("            ", "                ")
    if idx == "k":
        r = r % ("k * 2", "k * 2", "k * 2 + 1", "k * 2 + 1")
    else:
        r = r % ("0", "0", "1", "1")
        r += "                out += 2;\n"
    s += r + "            }\n"
    if idx != "k":
        s += "            out -= 8;\n"
    return s
REPL = {}
for stepin in (0, 1):
    for idx in ("k", "p"):
        body = loop(stepin, idx, 0)
        for pn, pr in [("", ""), ("u", "#pragma opt_unroll_count 4\n"), ("l", "#pragma ppc_unroll_instructions_limit 128\n")]:
            nm = "s%d%s%s" % (stepin, idx, pn)
            REPL[nm] = [(F, pr + F.replace(I0, body).replace("    Sint32 x, skip, step;\n", "    Sint32 x, skip, step;\n    Sint32 k;\n"))]
SCORE = ["fn_8040A0E0"]
