SYMBOLS = {"fn_8040A630": "void fn_8040A630(Uint8 *r0, Uint8 *r1, Uint8 *r2) {"}
DECL = "    Sint32 i, j, v, t;\n"
A1 = """    v = 0;
    for (i = 0; i < 16; i += 2) {
        r0[i] = v;
        v++;
        r0[i + 1] = v;
        v += 2;
    }
"""
A1b = """    v = 0;
    i = 0;
    while (i < 16) {
        r0[i++] = v++;
        r0[i++] = v;
        v += 2;
    }
"""
A1c = """    v = 0;
    for (i = 0; i < 16;) {
        r0[i++] = v++;
        r0[i++] = v;
        v += 2;
    }
"""
A2 = """    for (; i < 0xB0; i += 2) {
        r0[i] = v;
        r0[i + 1] = v;
        v++;
    }
"""
A2b = """    while (i < 0xB0) {
        r0[i++] = v;
        r0[i++] = v;
        v++;
    }
"""
A3 = """    for (; i < 0xC0; i++) {
        r0[i] = v;
        v++;
    }
    for (; i < 0x100; i++) {
        r0[i] = v < 0xFF ? v : 0xFF;
        v += 2;
    }
"""
B = """    v = 0x80;
    for (i = 0x80; i > 0x68; i -= 3) {
        r1[i] = v;
        r2[i] = v;
        r1[i - 1] = v;
        r2[i - 1] = v;
        r1[i - 2] = v;
        r2[i - 2] = v;
        v--;
    }
    for (j = i; j >= 0; j--) {
        t = v * j / i;
        r1[j] = t;
        r2[j] = t;
    }
    v = 0x80;
    for (i = 0x80; i < 0x98; i += 3) {
        r1[i] = v;
        r2[i] = v;
        r1[i + 1] = v;
        r2[i + 1] = v;
        r1[i + 2] = v;
        r2[i + 2] = v;
        v++;
    }
    for (j = i; j < 0x100; j++) {
        t = v + (0xFF - v) * (j - i) / (0xFF - i);
        r1[j] = t;
        r2[j] = t;
    }
"""
V = {}
V["base"] = DECL + A1 + A2 + A3 + B
V["a1b"] = DECL + A1b + A2 + A3 + B
V["a1c"] = DECL + A1c + A2 + A3 + B
V["a1b2b"] = DECL + A1b + A2b + A3 + B
V["a1c2b"] = DECL + A1c + A2b + A3 + B
BODIES = {}
Bs1 = B.replace("    v = 0x80;\n    for (i = 0x80; i > 0x68", "    i = 0x80;\n    v = 0x80;\n    for (; i > 0x68").replace("    v = 0x80;\n    for (i = 0x80; i < 0x98", "    i = 0x80;\n    v = 0x80;\n    for (; i < 0x98")
Bs2 = B.replace("    v = 0x80;\n    for (i = 0x80; i > 0x68", "    for (i = 0x80, v = 0x80; i > 0x68").replace("    v = 0x80;\n    for (i = 0x80; i < 0x98", "    for (i = 0x80, v = 0x80; i < 0x98")
Bs3 = B.replace("    v = 0x80;\n    for (i = 0x80; i > 0x68", "    i = v = 0x80;\n    for (; i > 0x68").replace("    v = 0x80;\n    for (i = 0x80; i < 0x98", "    i = v = 0x80;\n    for (; i < 0x98")
V = {}
V["s1"] = DECL + A1b + A2 + A3 + Bs1
V["s2"] = DECL + A1b + A2 + A3 + Bs2
V["s3"] = DECL + A1b + A2 + A3 + Bs3
V["d2"] = "    Sint32 i, v, j, t;\n" + A1b + A2 + A3 + B
V["d3"] = "    Sint32 v, i, j, t;\n" + A1b + A2 + A3 + B
BODIES = {}
import re as _re
def ren(s, a, b):
    return _re.sub(r"\b%s\b" % a, b, s)
Bh1, Bh2 = B.split("    v = 0x80;\n    for (i = 0x80; i < 0x98")
Bh2 = "    v = 0x80;\n    for (i = 0x80; i < 0x98" + Bh2
V = {}
for decl in ["i, v, k, w, j, t", "k, w, i, v, j, t", "i, v, j, t, k, w", "i, v, k, w, t, j", "i, v, k, w, j", "i, j, v, k, w, t"]:
    V["n_" + decl.replace(", ", "")] = "    Sint32 %s;\n" % decl + A1b + A2 + A3 + ren(ren(B, "i", "k"), "v", "w")
    V["h_" + decl.replace(", ", "")] = "    Sint32 %s;\n" % decl + A1b + A2 + A3 + Bh1 + ren(ren(Bh2, "i", "k"), "v", "w")
BODIES = {}
B2 = ren(ren(Bh1, "i", "k"), "v", "w")
B3 = Bh2.replace("j < 0x100", "j <= 0xFF")
V = {}
for decl in ["i, v, k, w, j, t, m, n", "i, v, k, w, m, n, j, t", "i, v, k, w, j, m, n, t", "i, v, k, w, m, n, t, j"]:
    V["x_" + decl.replace(", ", "")] = "    Sint32 %s;\n" % decl + A1b + A2 + A3 + B2 + ren(ren(B3, "i", "m"), "v", "n")
    V["y_" + decl.replace(", ", "")] = "    Sint32 %s;\n" % decl + A1b + A2 + A3 + B2 + ren(ren(B3, "i", "m"), "v", "n").replace("    for (j", "    for (k").replace("j - m", "k - m").replace("r1[j]", "r1[k]").replace("r2[j]", "r2[k]").replace("j <= 0xFF; j++", "k <= 0xFF; k++")
V["z"] = "    Sint32 i, v, k, w, j, t;\n" + A1b + A2 + A3 + B2 + ren(ren(B3, "i", "k"), "v", "w")
BODIES = {}
B3a = """    v = 0x80;
    for (i = 0x80; i < 0x98; i += 3) {
        r1[i] = v;
        r2[i] = v;
        r1[i + 1] = v;
        r2[i + 1] = v;
        r1[i + 2] = v;
        r2[i + 2] = v;
        v++;
    }
    j = i;
    for (; i <= 0xFF; i++) {
        t = v + (0xFF - v) * (i - j) / (0xFF - j);
        r1[i] = t;
        r2[i] = t;
    }
"""
V = {}
V["t1"] = "    Sint32 i, v, k, w, j, t;\n" + A1b + A2 + A3 + B2 + ren(ren(B3a, "i", "k"), "v", "w")
V["t2"] = "    Sint32 i, v, k, w, j, t;\n" + A1b + A2 + A3 + B2 + B3a
V["t3"] = "    Sint32 i, v, k, w, j, t;\n" + A1b + A2 + A3 + B2 + ren(B3a, "i", "k")
V["t4"] = "    Sint32 i, v, k, w, j, t;\n" + A1b + A2 + A3 + B2 + ren(B3a, "v", "w")
BODIES = {}
def ivfirst(s, i, v):
    return s.replace("    %s = 0x80;\n    for (%s = 0x80;" % (v, i), "    %s = 0x80;\n    %s = 0x80;\n    for (;" % (i, v))
def ivcomma(s, i, v):
    return s.replace("    %s = 0x80;\n    for (%s = 0x80;" % (v, i), "    for (%s = 0x80, %s = 0x80;" % (i, v))
C3 = ren(ren(B3a, "i", "k"), "v", "w")
V = {}
for d in ["i, v, k, w, j, t", "i, v, j, t, k, w", "i, v, k, w, t, j"]:
    tag = d.replace(", ", "")
    V["u1" + tag] = "    Sint32 %s;\n" % d + A1b + A2 + A3 + ivfirst(B2, "k", "w") + ivfirst(C3, "k", "w")
    V["u2" + tag] = "    Sint32 %s;\n" % d + A1b + A2 + A3 + ivcomma(B2, "k", "w") + ivcomma(C3, "k", "w")
    V["u3" + tag] = "    Sint32 %s;\n" % d + A1b + A2 + A3 + B2 + ivfirst(C3, "k", "w")
    V["u4" + tag] = "    Sint32 %s;\n" % d + A1b + A2 + A3 + ivfirst(B2, "k", "w") + C3
BODIES = {}
import itertools as _it
C3x = ren(ren(ren(ren(B3a, "i", "P"), "v", "Q"), "j", "R"), "t", "S")
V = {}
for perm in _it.permutations("PQRS"):
    tag = "".join(perm)
    V["p" + tag] = "    Sint32 i, v, k, w, j, t;\n    Sint32 %s;\n" % ", ".join(perm) + A1b + A2 + A3 + B2 + C3x
    V["q" + tag] = "    Sint32 %s;\n    Sint32 i, v, k, w, j, t;\n" % ", ".join(perm) + A1b + A2 + A3 + B2 + C3x
BODIES = {}
A1i = A1b.replace("    v = 0;\n    i = 0;\n", "    i = 0;\n    v = 0;\n")
H = "    Sint32 i, v, k, w, j, t;\n    Sint32 S, P, Q, R;\n"
V = {}
for a in ("A1b", "A1i"):
    AA = globals()[a]
    V[a + "_0"] = H + AA + A2 + A3 + B2 + C3x
    V[a + "_1"] = H + AA + A2 + A3 + ivfirst(B2, "k", "w") + C3x
    V[a + "_2"] = H + AA + A2 + A3 + ivfirst(B2, "k", "w") + ivfirst(C3x, "P", "Q")
    V[a + "_3"] = H + AA + A2 + A3 + B2 + ivfirst(C3x, "P", "Q")
    V[a + "_4"] = H + AA + A2 + A3 + ivcomma(B2, "k", "w") + ivcomma(C3x, "P", "Q")
BODIES = {}
def ivcopy(s, i, v):
    return s.replace("    %s = 0x80;\n    for (%s = 0x80;" % (v, i), "    %s = 0x80;\n    %s = %s;\n    for (;" % (i, v, i))
def ivchain(s, i, v):
    return s.replace("    %s = 0x80;\n    for (%s = 0x80;" % (v, i), "    %s = %s = 0x80;\n    for (;" % (v, i))
V = {}
V["c1"] = H + A1i + A2 + A3 + ivcopy(B2, "k", "w") + ivcopy(C3x, "P", "Q")
V["c2"] = H + A1i + A2 + A3 + ivchain(B2, "k", "w") + ivchain(C3x, "P", "Q")
BODIES = {}
BODIES = {}
_A = "void fn_8040A630(Uint8 *r0, Uint8 *r1, Uint8 *r2) {"
_E = "/* Finish. */"
REPL = {}
for p in ["opt_propagation off", "opt_common_subs off", "opt_lifetimes off", "opt_dead_assignments off", "opt_loop_invariants off", "opt_strength_reduction off", "opt_pointer_analysis on"]:
    nm = p.split()[0]
    REPL[nm] = [(_A, "#pragma %s\n%s" % (p, _A)), (_E, "#pragma %s reset\n%s" % (nm, _E))]
SCORE = ["fn_8040A630"]
