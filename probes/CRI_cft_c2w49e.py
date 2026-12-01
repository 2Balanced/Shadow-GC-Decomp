import itertools as _it
SYMBOLS = {"fn_8040A30C": "void fn_8040A30C(CftDst *dst, CftArg *arg, Uint8 *tbl) {"}
DECL = {"y": "    Sint32 y;\n", "bw": "    Sint32 bw;\n", "bh": "    Sint32 bh;\n", "out": "    Uint32 *out;\n", "src": "    Uint32 *src;\n", "pitch": "    Uint32 pitch;\n"}
INIT = """    src = dst->f00;
    pitch = (Uint32)dst->f0C;
    out = arg->f00;
    bw = (Sint32)arg->f04 / 4;
    bh = (Sint32)arg->f08 / 4;
    skip = ((Sint32)arg->f0C - (Sint32)arg->f04) / 4;
"""
LOOP = """    for (y = 0; y < bh; y++) {
        for (x = 0; x < bw; x++) {
            for (r = 0; r < 4; r++) {
                w = *src;
                src += pitch / 4;
                out[r * 2] &= (w & 0xFF000000) | ((w >> 8) & 0xFF00) | 0xFF00FF;
                out[r * 2 + 1] &= ((w << 16) & 0xFF000000) | ((w & 0xFF) << 8) | 0xFF00FF;
            }
            src = src - pitch / 4 * 4 + 1;
            out += 16;
        }
        src += pitch / 4 * 3;
        out += skip * 16;
    }
"""
V = {}
for perm in [("y", "bw", "bh", "out", "src", "pitch"), ("y", "bw", "bh", "out", "src"), ("pitch", "y", "bw", "bh", "out", "src"), ("y", "bw", "bh", "out", "pitch", "src")]:
    rest = [k for k in DECL if k not in perm]
    d = "".join(DECL[k] for k in perm + tuple(rest)) + "    Sint32 x, r, skip;\n    Uint32 w;\n"
    V["_".join(perm)] = d + INIT + LOOP
    d2 = "    Sint32 x, r, skip;\n    Uint32 w;\n" + "".join(DECL[k] for k in perm + tuple(rest))
    V["b_" + "_".join(perm)] = d2 + INIT + LOOP
BODIES = {"fn_8040A30C": V}
BASE = "".join(DECL[k] for k in ("y", "bw", "bh", "out", "src", "pitch"))
LOOPpw = LOOP.replace("pitch / 4", "pw")
V = {}
for pos in range(7):
    ks = ["y", "bw", "bh", "out", "src", "pitch"]
    dd = [DECL[k] for k in ks]
    dd.insert(pos, "    Uint32 pw;\n")
    d = "".join(dd) + "    Sint32 x, r, skip;\n    Uint32 w;\n"
    V["pw%d" % pos] = d + INIT + "    pw = pitch / 4;\n" + LOOPpw
    V["pwa%d" % pos] = d + INIT.replace("    out = arg->f00;\n", "    pw = pitch / 4;\n    out = arg->f00;\n") + LOOPpw
BODIES = {"fn_8040A30C": V}
D6 = "".join(DECL[k] for k in ["y", "bw", "bh", "out", "src", "pitch"]) + "    Uint32 pw;\n    Sint32 x, r, skip;\n    Uint32 w;\n"
L = {"bw": "    bw = (Sint32)arg->f04 / 4;\n", "bh": "    bh = (Sint32)arg->f08 / 4;\n", "pitch": "    pitch = (Uint32)dst->f0C;\n", "pw": "    pw = pitch / 4;\n",
     "skip": "    skip = ((Sint32)arg->f0C - (Sint32)arg->f04) / 4;\n", "out": "    out = arg->f00;\n", "src": "    src = dst->f00;\n"}
V = {}
for o in [("bw", "bh", "pitch", "pw", "skip", "out", "src"), ("bw", "bh", "pitch", "skip", "pw", "out", "src"), ("bw", "bh", "pitch", "skip", "out", "src", "pw"),
          ("bw", "bh", "skip", "out", "src", "pitch", "pw"), ("pitch", "pw", "bw", "bh", "skip", "out", "src")]:
    V["o_" + "_".join(o)] = D6 + "".join(L[k] for k in o) + LOOPpw
BODIES = {"fn_8040A30C": V}
D7 = D6.replace("    Uint32 w;\n", "    Uint32 w, a, b;\n")
INI = "".join(L[k] for k in ("bw", "bh", "pitch", "pw", "skip", "out", "src"))
OLD = """                out[r * 2] &= (w & 0xFF000000) | ((w >> 8) & 0xFF00) | 0xFF00FF;
                out[r * 2 + 1] &= ((w << 16) & 0xFF000000) | ((w & 0xFF) << 8) | 0xFF00FF;
"""
E = {}
E["ab"] = """                a = (w & 0xFF000000) | ((w >> 8) & 0xFF00) | 0xFF00FF;
                b = ((w << 16) & 0xFF000000) | ((w & 0xFF) << 8) | 0xFF00FF;
                out[r * 2] &= a;
                out[r * 2 + 1] &= b;
"""
E["ab2"] = """                a = ((w >> 8) & 0xFF00) | (w & 0xFF000000) | 0xFF00FF;
                b = ((w & 0xFF) << 8) | ((w << 16) & 0xFF000000) | 0xFF00FF;
                out[r * 2] &= a;
                out[r * 2 + 1] &= b;
"""
E["sw"] = """                out[r * 2] &= ((w >> 8) & 0xFF00) | (w & 0xFF000000) | 0xFF00FF;
                out[r * 2 + 1] &= ((w & 0xFF) << 8) | ((w << 16) & 0xFF000000) | 0xFF00FF;
"""
E["ff"] = """                out[r * 2] &= 0xFF00FF | (w & 0xFF000000) | ((w >> 8) & 0xFF00);
                out[r * 2 + 1] &= 0xFF00FF | ((w << 16) & 0xFF000000) | ((w & 0xFF) << 8);
"""
E["exp"] = """                out[r * 2] = out[r * 2] & ((w & 0xFF000000) | ((w >> 8) & 0xFF00) | 0xFF00FF);
                out[r * 2 + 1] = out[r * 2 + 1] & (((w << 16) & 0xFF000000) | ((w & 0xFF) << 8) | 0xFF00FF);
"""
E["mid"] = """                out[r * 2] &= (w & 0xFF000000) | 0xFF0000 | ((w >> 8) & 0xFF00) | 0xFF;
                out[r * 2 + 1] &= ((w << 16) & 0xFF000000) | 0xFF0000 | ((w & 0xFF) << 8) | 0xFF;
"""
V = {}
for k, e in E.items():
    V[k] = D7 + INI + LOOPpw.replace(OLD, e)
BODIES = {"fn_8040A30C": V}
E2 = {}
M0 = ["(w & 0xFF000000) | ((w >> 8) & 0xFF00) | 0xFF00FF", "((w >> 8) & 0xFF00) | (w & 0xFF000000) | 0xFF00FF"]
M1 = ["((w << 16) & 0xFF000000) | ((w & 0xFF) << 8) | 0xFF00FF", "((w & 0xFF) << 8) | ((w << 16) & 0xFF000000) | 0xFF00FF"]
V = {}
for i0, m0 in enumerate(M0):
    for i1, m1 in enumerate(M1):
        for f in range(4):
            a = "out[r * 2] & (%s)" % m0 if f & 1 == 0 else "(%s) & out[r * 2]" % m0
            b = "out[r * 2 + 1] & (%s)" % m1 if f & 2 == 0 else "(%s) & out[r * 2 + 1]" % m1
            e = "                out[r * 2] = %s;\n                out[r * 2 + 1] = %s;\n" % (a, b)
            V["x%d%d%d" % (i0, i1, f)] = D7 + INI + LOOPpw.replace(OLD, e)
BODIES = {"fn_8040A30C": V}
V = {"exp": D7 + INI + LOOPpw.replace(OLD, E["exp"])}
BODIES = {"fn_8040A30C": V}
V = {}
V["ba"] = D7 + INI + LOOPpw.replace(OLD, """                b = ((w << 16) & 0xFF000000) | ((w & 0xFF) << 8) | 0xFF00FF;
                a = (w & 0xFF000000) | ((w >> 8) & 0xFF00) | 0xFF00FF;
                out[r * 2] = out[r * 2] & a;
                out[r * 2 + 1] = out[r * 2 + 1] & b;
""")
V["ba2"] = D7.replace("w, a, b", "w, b, a") + INI + LOOPpw.replace(OLD, """                b = ((w << 16) & 0xFF000000) | ((w & 0xFF) << 8) | 0xFF00FF;
                a = (w & 0xFF000000) | ((w >> 8) & 0xFF00) | 0xFF00FF;
                out[r * 2] = out[r * 2] & a;
                out[r * 2 + 1] = out[r * 2 + 1] & b;
""")
V["ab3"] = D7 + INI + LOOPpw.replace(OLD, """                a = (w & 0xFF000000) | ((w >> 8) & 0xFF00) | 0xFF00FF;
                b = ((w << 16) & 0xFF000000) | ((w & 0xFF) << 8) | 0xFF00FF;
                out[r * 2] = out[r * 2] & a;
                out[r * 2 + 1] = out[r * 2 + 1] & b;
""")
BODIES = {"fn_8040A30C": V}
P0a = ["(w & 0xFF000000)", "((w >> 24) << 24)"]
P0b = ["((w >> 8) & 0xFF00)", "(((w >> 16) & 0xFF) << 8)"]
P1a = ["((w << 16) & 0xFF000000)", "(((w >> 8) & 0xFF) << 24)"]
P1b = ["((w & 0xFF) << 8)", "((w << 24) >> 16)"]
V = {}
n = 0
for a0 in P0a:
    for b0 in P0b:
        for a1 in P1a:
            for b1 in P1b:
                for order in range(2):
                    m0 = "%s | %s | 0xFF00FF" % ((a0, b0) if order == 0 else (b0, a0))
                    m1 = "%s | %s | 0xFF00FF" % ((a1, b1) if order == 0 else (b1, a1))
                    e = "                out[r * 2] &= %s;\n                out[r * 2 + 1] &= %s;\n" % (m0, m1)
                    V["f%02d" % n] = D7 + INI + LOOPpw.replace(OLD, e)
                    e = "                out[r * 2] = out[r * 2] & (%s);\n                out[r * 2 + 1] = out[r * 2 + 1] & (%s);\n" % (m0, m1)
                    V["g%02d" % n] = D7 + INI + LOOPpw.replace(OLD, e)
                    n += 1
BODIES = {"fn_8040A30C": V}
m0 = "(w & 0xFF000000) | ((w >> 8) & 0xFF00) | 0xFF00FF"
m1 = "((w << 16) & 0xFF000000) | ((w & 0xFF) << 8) | 0xFF00FF"
def mk(inner, blockadv="            out += 16;\n"):
    lp = LOOPpw
    i0 = lp.index("            for (r = 0;")
    i1 = lp.index("            src = src - pw")
    lp = lp[:i0] + "            for (r = 0; r < 4; r++) {\n" + inner + "            }\n" + lp[i1:]
    return D7 + INI + lp.replace("            out += 16;\n", blockadv)
V = {}
V["L1"] = mk("                w = *src;\n                src += pw;\n                out[0] &= %s;\n                out[1] &= %s;\n                out += 2;\n" % (m0, m1), "            out += 8;\n")
V["L2"] = mk("                w = *src;\n                src += pw;\n                *out++ &= %s;\n                *out++ &= %s;\n" % (m0, m1), "            out += 8;\n")
V["L3"] = mk("                w = *src;\n                out[r * 2] &= %s;\n                out[r * 2 + 1] &= %s;\n                src += pw;\n" % (m0, m1))
V["L4"] = mk("                w = src[r * pw];\n                out[r * 2] &= %s;\n                out[r * 2 + 1] &= %s;\n" % (m0, m1))
V["L5"] = mk("                w = *src;\n                src += pw;\n                out[0] = out[0] & (%s);\n                out[1] = out[1] & (%s);\n                out += 2;\n" % (m0, m1), "            out += 8;\n")
BODIES = {"fn_8040A30C": V}
V = {}
for dn, d in [("wb", "w, b"), ("bw", "b, w")]:
    DD = D7.replace("    Uint32 w, a, b;\n", "    Uint32 %s;\n" % d)
    for k, (t, e1) in enumerate([("((w << 16) & 0xFF000000) | ((w & 0xFF) << 8)", "b | 0xFF00FF"), ("((w & 0xFF) << 8) | ((w << 16) & 0xFF000000)", "b | 0xFF00FF"), ("((w << 16) & 0xFF000000) | ((w & 0xFF) << 8) | 0xFF00FF", "b")]):
        inner = "                w = *src;\n                src += pw;\n                b = %s;\n                out[r * 2] = out[r * 2] & (%s);\n                out[r * 2 + 1] = out[r * 2 + 1] & (%s);\n" % (t, m0, e1)
        lp = LOOPpw
        i0 = lp.index("            for (r = 0;"); i1 = lp.index("            src = src - pw")
        V["%s%d" % (dn, k)] = DD + INI + lp[:i0] + "            for (r = 0; r < 4; r++) {\n" + inner + "            }\n" + lp[i1:]
        V["%s%dc" % (dn, k)] = V["%s%d" % (dn, k)].replace("out[r * 2] = out[r * 2] & (%s);" % m0, "out[r * 2] &= %s;" % m0).replace("out[r * 2 + 1] = out[r * 2 + 1] & (%s);" % e1, "out[r * 2 + 1] &= %s;" % e1)
BODIES = {"fn_8040A30C": V}
V = {}
def mkx(rowfn, DD, post="            src = src - pw * 4 + 1;\n            out += 16;\n"):
    rows = "".join(rowfn(k) for k in range(4))
    lp = LOOPpw
    i0 = lp.index("            for (r = 0;"); i1 = lp.index("        }\n        src += pw * 3")
    return DD + INI + lp[:i0] + rows + post + lp[i1:]
DWB = D7.replace("    Uint32 w, a, b;\n", "    Uint32 w, b;\n")
V["x0"] = mkx(lambda k: "            w = *src;\n            src += pw;\n            out[%d] &= %s;\n            out[%d] &= %s;\n" % (2*k, m0, 2*k+1, m1), D7)
V["x1"] = mkx(lambda k: "            w = *src;\n            src += pw;\n            b = ((w << 16) & 0xFF000000) | ((w & 0xFF) << 8);\n            out[%d] = out[%d] & (%s);\n            out[%d] = out[%d] & (b | 0xFF00FF);\n" % (2*k, 2*k, m0, 2*k+1, 2*k+1), DWB)
V["x2"] = mkx(lambda k: "            w = *src;\n            src += pw;\n            b = ((w << 16) & 0xFF000000) | ((w & 0xFF) << 8);\n            out[%d] &= %s;\n            out[%d] &= b | 0xFF00FF;\n" % (2*k, m0, 2*k+1), DWB)
V["x3"] = mkx(lambda k: "            w = *src;\n            src += pw;\n            out[%d] = out[%d] & (%s);\n            out[%d] = out[%d] & (%s);\n" % (2*k, 2*k, m0, 2*k+1, 2*k+1, m1), D7)
BODIES = {"fn_8040A30C": V}
V = {}
def rowv(names, wn=None):
    def f(k):
        b = names[k]; w = wn[k] if wn else "w"
        return ("            %s = *src;\n            src += pw;\n            %s = ((%s << 16) & 0xFF000000) | ((%s & 0xFF) << 8);\n            out[%d] = out[%d] & (%s);\n            out[%d] = out[%d] & (%s | 0xFF00FF);\n"
                % (w, b, w, w, 2*k, 2*k, m0.replace("w", w), 2*k+1, 2*k+1, b))
    return f
for nm, names, decl in [("alt", "bcbc", "w, b, c"), ("alt2", "bcbc", "w, c, b"), ("four", "bcde", "w, b, c, d, e"), ("four2", "bcde", "w, e, d, c, b"), ("pair", "bbcc", "w, b, c"), ("pair2", "bbcc", "w, c, b")]:
    V[nm] = mkx(rowv(names), D7.replace("    Uint32 w, a, b;\n", "    Uint32 %s;\n" % decl))
V["wfour"] = mkx(rowv("bcde", ["w", "x1", "x2", "x3"]), D7.replace("    Uint32 w, a, b;\n", "    Uint32 w, b, c, d, e, x1, x2, x3;\n"))
BODIES = {"fn_8040A30C": V}
V = {"x1": mkx(lambda k: "            w = *src;\n            src += pw;\n            b = ((w << 16) & 0xFF000000) | ((w & 0xFF) << 8);\n            out[%d] = out[%d] & (%s);\n            out[%d] = out[%d] & (b | 0xFF00FF);\n" % (2*k, 2*k, m0, 2*k+1, 2*k+1), DWB)}
BODIES = {"fn_8040A30C": V}
