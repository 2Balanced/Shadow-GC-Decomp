"""Wave 58 (agent G4): EffectShimmerRW3::vf_0x10 (Draw) step 1, where the @N count goes. Each
variant changes one spelling with the code meant to stay the same; build/t/np.py prints the rows
and the unit's @N gaps against retail's (this source: parse +1, optimizer +16, conversion +2,
after -5)."""
import os

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "EffectShimmerRW3.cpp")).read()
_a = _src.index("void EffectShimmerRW3::vf_0x10() {")
_b = _src.index("\n}\n", _a) + 3
DRAW = _src[_a:_b]


def R(d):
    return [(DRAW, d)]


QUADF = "    for (int i = 0; i < 4; i++) {\n"
QUADW = "    int i = 0;\n    while (i < 4) {\n"
QEND = "        m_quad[i].v = (v[1] - v[0]) * (qy / rect.h) + v[0];\n    }\n"
QENDW = "        m_quad[i].v = (v[1] - v[0]) * (qy / rect.h) + v[0];\n        i++;\n    }\n"


def quadw(d):
    return d.replace(QUADF, "    int q = 0;\n    while (q < 4) {\n").replace(
        QEND, QEND.replace("    }\n", "        q++;\n    }\n")).replace("switch (i) {", "switch (q) {").replace(
        "m_quad[i].", "m_quad[q].")


REPL = {
    "base": R(DRAW + " "),
    "quadw": R(quadw(DRAW)),
}

# case-level loops: rewrite one case's row/col/i loop as while
C0 = DRAW.index("    case 0: {")
C1 = DRAW.index("    case 1: {")
E = DRAW.index("        if (ended) {")


def case_while(d, which, loops):
    c0 = d.index("    case 0: {")
    c1 = d.index("    case 1: {")
    e = d.index("        if (ended) {")
    part = d[c0:c1] if which == 0 else d[c1:e]
    if "i" in loops:
        part = part.replace("                for (int i = 0; i < 2; i++) {\n",
                            "                int i = 0;\n                while (i < 2) {\n")
        part = part.replace("                        continue;\n",
                            "                        i++;\n                        continue;\n")
        k = part.rindex("                }\n            }\n")
        part = part[:k] + "                    i++;\n                }\n            }\n" + part[k + 32:]
    if "col" in loops:
        part = part.replace("            for (int col = 0; col < m_counts[0] + 1; col++) {\n",
                            "            int col = 0;\n            while (col < m_counts[0] + 1) {\n")
        k = part.rindex("            }\n        }\n")
        part = part[:k] + "                col++;\n            }\n        }\n" + part[k + 24:]
    if "row" in loops:
        part = part.replace("        for (int row = 0; row < m_counts[1]; row++) {\n",
                            "        int row = 0;\n        while (row < m_counts[1]) {\n")
        # row's closing brace: the line "        }\n" right before break / if (ended)
        k = part.rindex("        }\n")
        part = part[:k] + "            row++;\n        }\n" + part[k + 10:]
    if which == 0:
        return d[:c0] + part + d[c1:]
    return d[:c1] + part + d[e:]


for w in (0, 1):
    for loops in (("row",), ("col",), ("i",), ("row", "col", "i")):
        REPL["c%d_%s" % (w, "_".join(loops))] = R(case_while(DRAW, w, loops))
REPL["all_while"] = R(quadw(case_while(case_while(DRAW, 0, ("row", "col", "i")), 1, ("row", "col", "i"))))
