# Wave 57 (C6): fn_8040A0E0, retail's step copies (subi r31,r11,4; mr r7,r31; mr r4,r31, then
# subi r26,r11,4 for row 4): per-row inlines that take the pitch by value and write it, post-
# increment walks, and step variables assigned per row.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_8040A0E0(CftDst *dst, CftArg *arg, Uint8 *tbl) {\n"
a = SRC.index(H); e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
LOOP0 = F[F.index("        for (x = 0; x < bw; x++) {\n"):F.index("        src += pitch * 3 + (pitch - width);\n")]
DECL = ("    Sint32 x, skip, step;\n", "    Sint32 x, skip, step;\n    Uint8 *s1, *s2, *s3, *s4;\n")

BODY = """    Uint32 a, b;
    a = (tbl[s[0]] << 24) | (tbl[s[1]] << 8);
    b = (tbl[s[2]] << 24) | (tbl[s[3]] << 8);
    o[0] = o[0] & (a | 0xFF00FF);
    o[1] = o[1] & (b | 0xFF00FF);
"""
TAILS = {
    "pm": "    s += 4;\n    pitch -= 4;\n    return s + pitch;\n",
    "pm2": "    pitch -= 4;\n    s += 4;\n    s += pitch;\n    return s;\n",
    "pe": "    s += 4;\n    s += pitch - 4;\n    return s;\n",
}
PP = """    Uint32 a, b;
    a = tbl[*s++] << 24;
    a |= tbl[*s++] << 8;
    b = tbl[*s++] << 24;
    b |= tbl[*s++] << 8;
    o[0] = o[0] & (a | 0xFF00FF);
    o[1] = o[1] & (b | 0xFF00FF);
"""


def inl(ptrs):
    s = "        for (x = 0; x < bw; x++) {\n"
    if ptrs:
        ps = ["src", "s1", "s2", "s3", "s4"]
        for i in range(4):
            s += "            %s = cft_row(out + %d, %s, tbl, pitch);\n" % (ps[i + 1], 2 * i, ps[i])
        s += "            src = s4 - pitch * 4 + 4;\n"
    else:
        for i in range(4):
            s += "            src = cft_row(out + %d, src, tbl, pitch);\n" % (2 * i)
        s += "            src = src - pitch * 4 + 4;\n"
    s += "            out += 16;\n        }\n"
    return s


REPL = {"base": []}
for bn, body in (("B", BODY), ("P", PP)):
    for tn, tail in TAILS.items():
        fn = "static inline Uint8 *cft_row(Uint32 *o, Uint8 *s, Uint8 *tbl, Sint32 pitch) {\n" + body + tail + "}\n\n"
        for pn, ptrs in (("p", 1), ("1", 0)):
            REPL[bn + tn + pn] = [(F, fn + F.replace(LOOP0, inl(ptrs)).replace(*DECL))]

# written-out rows walking with post-increments
ROWP = """            a = tbl[*src++] << 24;
            a |= tbl[*src++] << 8;
            b = tbl[*src++] << 24;
            b |= tbl[*src++] << 8;
            out[%d] = out[%d] & (a | 0xFF00FF);
            out[%d] = out[%d] & (b | 0xFF00FF);
            src += %s;
"""


def wpp(stepf, pre=""):
    s = "        for (x = 0; x < bw; x++) {\n" + pre
    for i in range(4):
        s += ROWP % (2 * i, 2 * i, 2 * i + 1, 2 * i + 1, stepf(i))
    s += "            src = src - pitch * 4 + 4;\n            out += 16;\n        }\n"
    return s


REPL["wpe"] = [(F, F.replace(LOOP0, wpp(lambda i: "pitch - 4")))]
REPL["wpv"] = [(F, F.replace(LOOP0, wpp(lambda i: "step", "            step = pitch - 4;\n")))]
SCORE = ["fn_8040A0E0"]
