"""Wave 60 (X1): fn_804165D8 on the W60X1a shape t_seen_for (j zeroed before found in the 1/2 and
doIt loops; the type loop's flag a variable of its own, `seen`, zeroed after j).
Variants: the flag word read without the flags local (a CSE temporary instead of a web), the doIt
loop's flag as doIt itself, the first loop's counters swapped."""
import re

SRC = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()
_a = SRC.index('extern "C" int fn_804165D8(MotionPlayWork *work, int mode, int from, int to) {')
S0 = SRC[_a:SRC.index("\n}\n", _a) + 3]


def rep(s, pairs):
    for o, n in pairs:
        assert s.count(o) >= 1, o[:80]
        s = s.replace(o, n, 1)
    return s


F1 = "            found = 0;\n            for (j = 0; j < n2; j++) {"
F2 = "        found = 0;\n        for (j = 0; j < work->m_layerCount; j++) {"
F3 = "        found = 0;\n        for (j = 0; j < n2; j++) {"
SEEN = [(F1, "            for (j = 0, found = 0; j < n2; j++) {"),
        (F2, "        for (j = 0, found = 0; j < work->m_layerCount; j++) {"),
        (F3, "        for (j = 0, seen = 0; j < n2; j++) {"),
        ("                    if (found) {\n                        break;\n                    }\n                }\n                if (index == to) {\n                    found = 1;",
         "                    if (seen) {\n                        break;\n                    }\n                }\n                if (index == to) {\n                    seen = 1;"),
        ("    int found;\n", "    int found;\n    int seen;\n")]
S = rep(S0, SEEN)

# the three loop bodies, located in S
i12 = S.index("            for (j = 0, found = 0; j < n2; j++) {")
idoit = S.index("        for (j = 0, found = 0; j < work->m_layerCount; j++) {")
itype = S.index("        for (j = 0, seen = 0; j < n2; j++) {")
iend = S.index("        for (j = 0, pos = -1; j < n2; j++) {", itype)
B12, BDO, BTY = S[i12:idoit], S[idoit:itype], S[itype:iend]


def noflags(b):
    b = b.replace("flags = blend->m_flags;\n", "", 1)
    b = re.sub(r"\(flags & ", "(blend->m_flags & ", b)
    b = b.replace("if (flags & 1)", "if (blend->m_flags & 1)")
    return b


def doitflag(b):
    b = b.replace("for (j = 0, found = 0;", "for (j = 0, doIt = 0;")
    i = b.index("        if (!found) {")
    head = b[:i].replace("found = 1;", "doIt = 1;").replace("if (found) {", "if (doIt) {")
    return head + b[i:].replace("        if (!found) {", "        if (!doIt) {", 1)


def V(pairs):
    return [(S0, rep(S, pairs))]


REPL = {
    "seen": [(S0, S)],
    "nf_12": V([(B12, noflags(B12))]),
    "nf_doit": V([(BDO, noflags(BDO))]),
    "nf_type": V([(BTY, noflags(BTY))]),
    "nf_all": V([(B12, noflags(B12)), (BDO, noflags(BDO)), (BTY, noflags(BTY))]),
    "doit_flag": V([(BDO, doitflag(BDO))]),
    "doit_flag_nf": V([(BDO, doitflag(noflags(BDO)))]),
}
SCORE = ["fn_804165D8"]
NFA = [(B12, noflags(B12)), (BDO, noflags(BDO)), (BTY, noflags(BTY))]
NFA_D = [(B12, noflags(B12)), (BDO, doitflag(noflags(BDO))), (BTY, noflags(BTY))]
N2E = [("    n2 = work->m_layerCount * 2;\n    for (i = 0, free = -1; i < count; i++) {\n        for (j = 0; j < n2; j++) {",
        "    for (i = 0, free = -1; i < count; i++) {\n        for (j = 0; j < work->m_layerCount * 2; j++) {")]
REPL["nfa_doit"] = V(NFA_D)
REPL["nfa_n2e"] = V(NFA + N2E)
REPL["nfa_doit_n2e"] = V(NFA_D + N2E)
