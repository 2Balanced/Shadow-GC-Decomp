import itertools as _it
SYMBOLS = {}
BODIES = {}
SCORE = ["fn_8040A0E0"]
_h = "void fn_8040A0E0(CftDst *dst, CftArg *arg, Uint8 *tbl) {\n"
_s = open("src/CRI/cft.c", "rb").read().decode().replace("\r\n", "\n")
_a = _s.index(_h); _e = _s.index("\n}\n", _a) + 3
_F = _s[_a:_e]
def withp(bodytxt, prag=()):
    pre = "".join("#pragma %s\n" % p for p in prag)
    post = "".join("#pragma %s reset\n" % p.split()[0] for p in prag)
    return [(_F, pre + _h + bodytxt + "}\n" + post)]
D = "    Sint32 y;\n    Sint32 bw;\n    Sint32 bh;\n    Uint32 *out;\n    Uint8 *src;\n    Sint32 pitch;\n    Sint32 width;\n    Sint32 x, skip, step;\n    Uint32 a, b;\n"
INI = """    width = (Sint32)arg->f04;
    bw = width / 4;
    bh = (Sint32)arg->f08 / 4;
    pitch = (Sint32)dst->f0C;
    skip = ((Sint32)arg->f0C - width) / 4;
    out = arg->f00;
    src = dst->f00;
"""
w0 = "(tbl[src[0]] << 24) | (tbl[src[1]] << 8)"
w1 = "(tbl[src[2]] << 24) | (tbl[src[3]] << 8)"
def row_ab(k):
    return ("            a = %s;\n            b = %s;\n            out[%d] = out[%d] & (a | 0xFF00FF);\n            out[%d] = out[%d] & (b | 0xFF00FF);\n" % (w0, w1, 2*k, 2*k, 2*k+1, 2*k+1))
def row_e(k):
    return ("            out[%d] &= %s | 0xFF00FF;\n            out[%d] &= %s | 0xFF00FF;\n" % (2*k, w0, 2*k+1, w1))
def body(row, adv, steptop, decl=D):
    rows = "".join(row(k) + adv for k in range(4))
    return (decl + INI + "    for (y = 0; y < bh; y++) {\n        for (x = 0; x < bw; x++) {\n" + steptop + rows +
            "            src = src - pitch * 4 + 4;\n            out += 16;\n        }\n        src += pitch * 3 + (pitch - width);\n        out += skip * 16;\n    }\n")
V = {}
V["ab_step"] = body(row_ab, "            src += 4;\n            src += step;\n", "            step = pitch - 4;\n")
V["ab_plain"] = body(row_ab, "            src += 4;\n            src += pitch - 4;\n", "")
V["e_step"] = body(row_e, "            src += 4;\n            src += step;\n", "            step = pitch - 4;\n")
V["e_plain"] = body(row_e, "            src += 4;\n            src += pitch - 4;\n", "")
REPL = {}
for k in V:
    REPL[k] = withp(V[k])
    REPL[k + "_da"] = withp(V[k], ["opt_dead_assignments off"])
    REPL[k + "_li"] = withp(V[k], ["opt_loop_invariants off"])
    REPL[k + "_dali"] = withp(V[k], ["opt_dead_assignments off", "opt_loop_invariants off"])
DR = D.replace("Sint32 x, skip, step;", "Sint32 x, r, skip, step;")
def bodyr(inner, steptop="", decl=DR, post="            src = src - pitch * 4 + 4;\n            out += 16;\n"):
    return (decl + INI + "    for (y = 0; y < bh; y++) {\n        for (x = 0; x < bw; x++) {\n" + steptop + "            for (r = 0; r < 4; r++) {\n" + inner + "            }\n" + post +
            "        }\n        src += pitch * 3 + (pitch - width);\n        out += skip * 16;\n    }\n")
V = {}
I_ab = "                a = %s;\n                b = %s;\n" % (w0, w1)
V["r1"] = bodyr(I_ab + "                *out = *out & (a | 0xFF00FF);\n                out++;\n                *out = *out & (b | 0xFF00FF);\n                out++;\n                src += 4;\n                src += step;\n", "            step = pitch - 4;\n", post="            src = src - pitch * 4 + 4;\n            out += 8;\n")
V["r2"] = bodyr(I_ab + "                *out++ &= a | 0xFF00FF;\n                *out++ &= b | 0xFF00FF;\n                src += 4;\n                src += step;\n", "            step = pitch - 4;\n", post="            src = src - pitch * 4 + 4;\n            out += 8;\n")
V["r3"] = bodyr(I_ab + "                out[0] &= a | 0xFF00FF;\n                out[1] &= b | 0xFF00FF;\n                out += 2;\n                src += 4;\n                src += pitch - 4;\n", post="            src = src - pitch * 4 + 4;\n            out += 8;\n")
V["r4"] = bodyr("                out[0] &= %s | 0xFF00FF;\n                out[1] &= %s | 0xFF00FF;\n                out += 2;\n                src += 4;\n                src += pitch - 4;\n" % (w0, w1), post="            src = src - pitch * 4 + 4;\n            out += 8;\n")
V["r5"] = bodyr("                *out++ &= %s | 0xFF00FF;\n                *out++ &= %s | 0xFF00FF;\n                src += pitch;\n" % (w0, w1), post="            src = src - pitch * 4 + 4;\n            out += 8;\n")
REPL = {}
for k in V:
    REPL[k] = withp(V[k])
    REPL[k + "_da"] = withp(V[k], ["opt_dead_assignments off"])
V = {}
V["ab_step"] = body(row_ab, "            src += 4;\n            src += step;\n", "            step = pitch - 4;\n")
V["ab_plain"] = body(row_ab, "            src += 4;\n            src += pitch - 4;\n", "")
REPL = {k: withp(V[k]) for k in V}
