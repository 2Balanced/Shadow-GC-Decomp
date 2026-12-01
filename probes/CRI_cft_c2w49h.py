SYMBOLS = {"fn_8040A0E0": "void fn_8040A0E0(CftDst *dst, CftArg *arg, Uint8 *tbl) {"}
INI = """    bw = (Sint32)arg->f04 / 4;
    bh = (Sint32)arg->f08 / 4;
    pitch = (Sint32)dst->f0C;
    skip = ((Sint32)arg->f0C - (Sint32)arg->f04) / 4;
    out = arg->f00;
    src = dst->f00;
"""
def body(decl, row, post, outer):
    rows = "".join(row(k) for k in range(4))
    return (decl + INI + "    for (y = 0; y < bh; y++) {\n        for (x = 0; x < bw; x++) {\n" + rows + post +
            "            out += 16;\n        }\n" + outer + "        out += skip * 16;\n    }\n")
D = "    Sint32 y;\n    Sint32 bw;\n    Sint32 bh;\n    Uint32 *out;\n    Uint8 *src;\n    Sint32 pitch;\n    Sint32 x, skip;\n    Uint32 a, b;\n"
W0 = ["(tbl[src[0]] << 24) | (tbl[src[1]] << 8)", "(tbl[src[1]] << 8) | (tbl[src[0]] << 24)"]
W1 = [w.replace("src[0]", "src[2]").replace("src[1]", "src[3]") for w in W0]
POST = ["            src = src - pitch * 4 + 4;\n", "            src -= pitch * 4;\n            src += 4;\n"]
OUT = ["        src += pitch * 3 + (pitch - (Sint32)arg->f04);\n", "        src += (pitch - (Sint32)arg->f04) + pitch * 3;\n"]
V = {}
for i, w0 in enumerate(W0):
    for order in range(3):
        def row(k, w0=w0, w1=W1[i], order=order):
            if order == 0:
                s = "            a = %s;\n            b = %s;\n            out[%d] = out[%d] & (a | 0xFF00FF);\n            out[%d] = out[%d] & (b | 0xFF00FF);\n" % (w0, w1, 2*k, 2*k, 2*k+1, 2*k+1)
            elif order == 1:
                s = "            a = %s;\n            out[%d] = out[%d] & (a | 0xFF00FF);\n            b = %s;\n            out[%d] = out[%d] & (b | 0xFF00FF);\n" % (w0, 2*k, 2*k, w1, 2*k+1, 2*k+1)
            else:
                s = "            a = %s;\n            b = %s;\n            out[%d] &= a | 0xFF00FF;\n            out[%d] &= b | 0xFF00FF;\n" % (w0, w1, 2*k, 2*k+1)
            return s + "            src += 4;\n            src += pitch - 4;\n"
        for p in range(2):
            for o in range(2):
                V["v%d%d%d%d" % (i, order, p, o)] = body(D, row, POST[p], OUT[o])
BODIES = {"fn_8040A0E0": V}
V = {}
w0, w1 = W0[0], W1[0]
def rowf(adv, w0=w0, w1=w1, tail=""):
    def row(k):
        return ("            a = %s;\n            b = %s;\n            out[%d] = out[%d] & (a | 0xFF00FF);\n            out[%d] = out[%d] & (b | 0xFF00FF);\n" % (w0, w1, 2*k, 2*k, 2*k+1, 2*k+1)) + adv
    return row
V["F1"] = body(D, rowf("            src += 4;\n            src += pitch - 4;\n"), POST[0], OUT[0])
V["F3"] = body(D, rowf("            src = src + 4 + (pitch - 4);\n"), POST[0], OUT[0])
V["F3b"] = body(D, rowf("            src = (src + 4) + (pitch - 4);\n"), POST[0], OUT[0])
V["F6"] = body(D, rowf("            src += pitch;\n"), POST[0], OUT[0])
DS = D.replace("    Sint32 x, skip;\n", "    Sint32 x, skip, step;\n")
V["F7"] = body(DS, rowf("            src += 4;\n            src += step;\n"), POST[0], OUT[0]).replace("    src = dst->f00;\n", "    src = dst->f00;\n    step = pitch - 4;\n")
V["F8"] = body(DS, rowf("            src += 4;\n            src += step;\n"), POST[0], OUT[0]).replace("        for (x = 0; x < bw; x++) {\n", "        for (x = 0; x < bw; x++) {\n            step = pitch - 4;\n")
V["F2"] = body(D, rowf("            src += pitch - 4;\n", "(tbl[*src++] << 24) | (tbl[*src++] << 8)", "(tbl[*src++] << 24) | (tbl[*src++] << 8)"), POST[0], OUT[0])
BODIES = {"fn_8040A0E0": V}
_s = open("src/CRI/cft.c", "rb").read().decode().replace("\r\n", "\n")
_h = "void fn_8040A0E0(CftDst *dst, CftArg *arg, Uint8 *tbl) {\n"
_a = _s.index(_h); _e = _s.index("\n}\n", _a) + 3
_F = _s[_a:_e]
def withp(bodytxt, prag):
    pre = "".join("#pragma %s\n" % p for p in prag)
    post = "".join("#pragma %s reset\n" % p.split()[0] for p in prag)
    return [(_F, pre + _h + bodytxt + "}\n" + post)]
PR = ["opt_dead_assignments off", "opt_loop_invariants off", "opt_propagation off", "opt_common_subs off", "opt_lifetimes off", "opt_strength_reduction off"]
REPL = {}
for vn in ["F1", "F6", "F7", "F2"]:
    for p in PR:
        REPL[vn + "_" + p.split()[0][4:]] = withp(V[vn], [p])
    REPL[vn + "_da_li"] = withp(V[vn], PR[:2])
BODIES = {}
SCORE = ["fn_8040A0E0"]
def bodyr(decl, inner, post=POST[0], outer=OUT[0]):
    return (decl + INI + "    for (y = 0; y < bh; y++) {\n        for (x = 0; x < bw; x++) {\n            for (r = 0; r < 4; r++) {\n" + inner + "            }\n" + post +
            "            out += 16;\n        }\n" + outer + "        out += skip * 16;\n    }\n")
DR = D.replace("    Sint32 x, skip;\n", "    Sint32 x, r, skip;\n")
V = {}
V["R1"] = bodyr(DR, "                out[r * 2] &= %s | 0xFF00FF;\n                out[r * 2 + 1] &= %s | 0xFF00FF;\n                src += 4;\n                src += pitch - 4;\n" % (w0, w1))
V["R2"] = bodyr(DR, "                a = %s;\n                b = %s;\n                out[r * 2] = out[r * 2] & (a | 0xFF00FF);\n                out[r * 2 + 1] = out[r * 2 + 1] & (b | 0xFF00FF);\n                src += 4;\n                src += pitch - 4;\n" % (w0, w1))
V["R3"] = bodyr(DR, "                out[r * 2] &= %s | 0xFF00FF;\n                out[r * 2 + 1] &= %s | 0xFF00FF;\n                src += pitch;\n" % (w0, w1))
V["R4"] = bodyr(DR, "                out[r * 2] &= (tbl[src[0]] << 24) | 0xFF0000 | (tbl[src[1]] << 8) | 0xFF;\n                out[r * 2 + 1] &= (tbl[src[2]] << 24) | 0xFF0000 | (tbl[src[3]] << 8) | 0xFF;\n                src += 4;\n                src += pitch - 4;\n")
REPL = {}
for k in V:
    REPL[k] = withp(V[k], [])
    REPL[k + "_da"] = withp(V[k], ["opt_dead_assignments off"])
V = {}
V["F7"] = body(DS, rowf("            src += 4;\n            src += step;\n"), POST[0], OUT[0]).replace("    src = dst->f00;\n", "    src = dst->f00;\n    step = pitch - 4;\n")
V["F8"] = body(DS, rowf("            src += 4;\n            src += step;\n"), POST[0], OUT[0]).replace("        for (x = 0; x < bw; x++) {\n", "        for (x = 0; x < bw; x++) {\n            step = pitch - 4;\n")
V["F9"] = body(DS, rowf("            src += 4;\n            src += step;\n"), POST[0], OUT[0]).replace("    src = dst->f00;\n", "    src = dst->f00;\n    step = pitch - 4;\n").replace("    pitch = (Sint32)dst->f0C;\n", "")
REPL = {}
for k in V:
    REPL[k] = withp(V[k], [])
import itertools as _it
_s = open("src/CRI/cft.c", "rb").read().decode().replace("\r\n", "\n")
_a = _s.index(_h); _e = _s.index("\n}\n", _a) + 3
_F = _s[_a:_e]
REPL = {}
P2 = ["opt_dead_assignments off", "opt_loop_invariants off", "opt_propagation off", "opt_lifetimes off", "opt_common_subs off"]
for k in ["F7", "F8"]:
    for n in (1, 2):
        for c in _it.combinations(P2, n):
            REPL[k + "_" + "_".join(p.split()[0][4:9] for p in c)] = withp(V[k], list(c))
