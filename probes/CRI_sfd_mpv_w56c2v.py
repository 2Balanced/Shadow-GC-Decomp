SCORE = ["fn_803F7368", "fn_803F770C"]
C8 = "            SFD_MPV_FIND(*si, 8, tmp3, pos, c, t, n1, n2, lim, p, i, found3)\n"
LIMM = [l for l in open("src/CRI/sfd_mpv.c", newline="").read().replace(chr(13), "").splitlines(True) if l.startswith("    lim = n2 + n1 - 3;")][0]
LIMM2 = LIMM.replace("n2 + n1", "n1 + n2")
N1T = "                n1 = (si->c1.len < 3) ? si->c1.len : 3;\n"
N1IF = "                if (si->c1.len < 3) {\n                    n1 = si->c1.len;\n                } else {\n                    n1 = 3;\n                }\n"
def exp(first, n1form, limf):
    s = ""
    if first:
        s += "            n1 = si->c1.len;\n            pos = fn_803D7038(si->c1.data, n1, 8);\n"
    else:
        s += "            pos = fn_803D7038(si->c1.data, si->c1.len, 8);\n"
    s += """            if (pos != NULL) {
                c = fn_803D7224(pos);
            } else if (si->c2.len == 0) {
                pos = NULL;
            } else {
"""
    s += n1form
    s += """                n2 = (si->c2.len < 3) ? si->c2.len : 3;
                memcpy(tmp3, si->c1.data + si->c1.len - n1, n1);
                memcpy(tmp3 + n1, si->c2.data, n2);
"""
    s += "                lim = %s;\n" % limf
    s += """                p = tmp3;
                for (i = 0; i < lim; p++, i++) {
                    if ((t = fn_803D7224(p)) & 8) {
                        c = t;
                        pos = si->c1.data + si->c1.len - n1 + i;
                        goto found3;
                    }
                }
                pos = fn_803D7038(si->c2.data, si->c2.len, 8);
                if (pos != NULL) {
                    c = fn_803D7224(pos);
                } else {
                    pos = NULL;
                }
            }
        found3:
"""
    return s
REPL = {
 "lim": [(LIMM, LIMM2)],
 "e0": [(LIMM, LIMM2), (C8, exp(False, N1T, "n1 + n2 - 3"))],
 "e1": [(LIMM, LIMM2), (C8, exp(True, N1T, "n1 + n2 - 3"))],
 "e2": [(LIMM, LIMM2), (C8, exp(True, N1IF, "n1 + n2 - 3"))],
 "e3": [(LIMM, LIMM2), (C8, exp(False, N1IF, "n1 + n2 - 3"))],
}
OPEN = """        i = (q + 4) - (si->c1.data + si->c1.len);
        if (i > 0) {
            if (i > si->c2.len) {
                return 1;
            }
            memcpy(buf, q, 4 - i);
            memcpy(buf + 4 - i, si->c2.data, i);
"""
def op(v):
    return OPEN.replace("i = (q", "%s = (q" % v).replace("(i > ", "(%s > " % v).replace("4 - i", "4 - %s" % v).replace("data, i)", "data, %s)" % v)
for v in ("n1", "n2", "lim"):
    REPL["f1" + v] = [(LIMM, LIMM2), (OPEN, op(v)), (C8, exp(False, N1IF, "n1 + n2 - 3"))]
    REPL["f2" + v] = [(LIMM, LIMM2), (OPEN, op(v))]
    REPL["f3" + v] = [(OPEN, op(v))]
_L = open("src/CRI/sfd_mpv.c", newline="").read().replace(chr(13), "").splitlines(True)
MN1 = [l for l in _L if l.startswith("    n1 = ((si).c1.len < 3)")][0]
W = len(MN1.rstrip("\n").rstrip("\\"))
def ml(s):
    return s.ljust(W) + chr(92) + chr(10)
MN1IF = ml("    if ((si).c1.len < 3) {") + ml("        n1 = (si).c1.len;") + ml("    } else {") + ml("        n1 = 3;") + ml("    }")
C4 = "            SFD_MPV_FIND(*si, 4, tmp4, pos2, c, t, n1, n2, lim, p, i, found4)\n"
REPL["g1"] = [(LIMM, LIMM2), (OPEN, op("n1")), (MN1, MN1IF)]
REPL["g2"] = [(LIMM, LIMM2), (OPEN, op("n1")), (C8, exp(False, N1IF, "n1 + n2 - 3")), (C4, exp(False, N1T, "n1 + n2 - 3").replace("tmp3", "tmp4").replace("found3", "found4").replace("pos", "pos2").replace(", 8)", ", 4)").replace("& 8)", "& 4)"))]
REPL["g3"] = [(LIMM, LIMM2), (OPEN, op("n1")), (C8, exp(False, N1IF, "n1 + n2 - 3")), (C4, exp(False, N1IF, "n1 + n2 - 3").replace("tmp3", "tmp4").replace("found3", "found4").replace("pos", "pos2").replace(", 8)", ", 4)").replace("& 8)", "& 4)"))]
G4 = [x for x in REPL["g3"] if x[0] != LIMM]
REPL["g4"] = G4
import itertools
DECL = "    s32 n1;\n    s32 n2;\n    s32 lim;\n    u8 *p;\n    s32 i;\n    if (q == NULL) {\n"
names = ["    s32 n1;\n", "    s32 n2;\n", "    s32 lim;\n", "    u8 *p;\n", "    s32 i;\n"]
for perm in itertools.permutations(range(5)):
    if perm == (0, 1, 2, 3, 4):
        continue
    REPL["d" + "".join(map(str, perm))] = G4 + [(DECL, "".join(names[k] for k in perm) + "    if (q == NULL) {\n")]
_C4 = [x for x in G4 if x[0] == C4][0][1]
_G4o = [x for x in G4 if x[0] != C4]
LP = "                lim = n1 + n2 - 3;\n                p = tmp4;\n                for (i = 0; i < lim; p++, i++) {\n"
def h(new):
    return _G4o + [(C4, _C4.replace(LP, new))]
REPL["h1"] = h("                i = 0;\n                lim = n1 + n2 - 3;\n                p = tmp4;\n                for (; i < lim; p++, i++) {\n")
REPL["h2"] = h("                p = tmp4;\n                i = 0;\n                lim = n1 + n2 - 3;\n                for (; i < lim; p++, i++) {\n")
REPL["h3"] = h("                lim = n1 + n2 - 3;\n                i = 0;\n                p = tmp4;\n                for (; i < lim; p++, i++) {\n")
REPL["h4"] = h("                p = tmp4;\n                lim = n1 + n2 - 3;\n                for (i = 0; i < lim; p++, i++) {\n")
REPL["h5"] = h("                for (lim = n1 + n2 - 3, p = tmp4, i = 0; i < lim; p++, i++) {\n")
REPL["h6"] = h("                for (i = 0, p = tmp4, lim = n1 + n2 - 3; i < lim; p++, i++) {\n")
SEC = "        if ((q + 4) - (si->c2.data + si->c2.len) > 0) {\n            return 1;\n        }\n"
def sec(v):
    return "        %s = (q + 4) - (si->c2.data + si->c2.len);\n        if (%s > 0) {\n            return 1;\n        }\n" % (v, v)
G4noOpen = [x for x in G4 if x[0] != OPEN]
REPL["j1"] = G4noOpen + [(SEC, sec("n1"))]
REPL["j2"] = G4 + [(SEC, sec("i"))]
REPL["j3"] = G4noOpen + [(SEC, sec("n1")), (OPEN, op("i"))]
REPL["j4"] = G4 + [(SEC, sec("n1"))]

REPL["m1"] = [(LIMM, LIMM2), (MN1, MN1IF)] + [(SEC, sec("n1"))]
REPL["m2"] = [(MN1, MN1IF)] + [(SEC, sec("n1"))]
REPL["m3"] = [(LIMM, LIMM2), (MN1, MN1IF)]
REPL["m4"] = [(MN1, MN1IF)]
C770 = "    if (si.c1.len == 0) {\n        return 0;\n    }\n    code = 0;\n    SFD_MPV_FIND(si, 0xCE, tmp1, pos, code, t, n1, n2, lim, p, i, found1)\n"
REPL["m5"] = REPL["m1"] + [(C770, C770.replace("    if (si.c1.len == 0) {\n", "    n1 = si.c1.len;\n    if (n1 == 0) {\n"))]
REPL["m6"] = REPL["m1"] + [(C770, C770.replace("    if (si.c1.len == 0) {\n", "    i = si.c1.len;\n    if (i == 0) {\n"))]
REPL["m7"] = [(C770, C770.replace("    if (si.c1.len == 0) {\n", "    n1 = si.c1.len;\n    if (n1 == 0) {\n"))]
REPL["m8"] = [(LIMM, LIMM2), (C770, C770.replace("    if (si.c1.len == 0) {\n", "    n1 = si.c1.len;\n    if (n1 == 0) {\n"))]
