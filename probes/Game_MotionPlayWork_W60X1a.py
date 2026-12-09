"""Wave 60 (X1): fn_804165D8, the order of the found/j zeroes.
Retail zeroes j before found in all three found loops (1/2 search: li j, li off, li found; doIt
loop: li j, li off, mr found <- j; mode 1/2 type loop: li off, li found); ours has found first.
"""
SRC = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()
_a = SRC.index('extern "C" int fn_804165D8(MotionPlayWork *work, int mode, int from, int to) {')
S = SRC[_a:SRC.index("\n}\n", _a) + 3]
F1 = "            found = 0;\n            for (j = 0; j < n2; j++) {"
F2 = "        found = 0;\n        for (j = 0; j < work->m_layerCount; j++) {"
F3 = "        found = 0;\n        for (j = 0; j < n2; j++) {"
assert S.count(F1) == 1 and S.count(F2) == 1 and S.count(F3) == 1
N1 = "            for (j = 0, found = 0; j < n2; j++) {"
N2 = "        for (j = 0, found = 0; j < work->m_layerCount; j++) {"
N3 = "        for (j = 0, found = 0; j < n2; j++) {"
W1 = "            j = 0;\n            found = 0;\n            for (; j < n2; j++) {"
W2 = "        j = 0;\n        found = 0;\n        for (; j < work->m_layerCount; j++) {"
W3 = "        j = 0;\n        found = 0;\n        for (; j < n2; j++) {"


def sub(pairs):
    s = S
    for o, n in pairs:
        s = s.replace(o, n, 1)
    return [(S, s)]


REPL = {
    "base": [],
    "for_all": sub([(F1, N1), (F2, N2), (F3, N3)]),
    "for_1": sub([(F1, N1)]),
    "for_2": sub([(F2, N2)]),
    "for_3": sub([(F3, N3)]),
    "for_12": sub([(F1, N1), (F2, N2)]),
    "stmt_all": sub([(F1, W1), (F2, W2), (F3, W3)]),
}
SCORE = ["fn_804165D8"]
# The type loop (F3): retail li off, li found (no copy); with for_all ours li found(<-j), li off.
ALL = [(F1, N1), (F2, N2)]
T0 = "        count = work->m_layerCount;\n        n2 = count * 2;\n" + F3
assert S.count(T0) == 1
REPL["t_found_first"] = sub(ALL + [(T0, "        found = 0;\n        count = work->m_layerCount;\n        n2 = count * 2;\n        for (j = 0; j < n2; j++) {")])
REPL["t_seen_for"] = sub(ALL + [(F3, "        for (j = 0, seen = 0; j < n2; j++) {"),
                                ("                    if (found) {\n                        break;\n                    }\n                }\n                if (index == to) {\n                    found = 1;",
                                 "                    if (seen) {\n                        break;\n                    }\n                }\n                if (index == to) {\n                    seen = 1;"),
                                ("    int found;\n", "    int found;\n    int seen;\n")])
REPL["t_seen_stmt"] = sub(ALL + [(F3, "        seen = 0;\n        for (j = 0; j < n2; j++) {"),
                                ("                    if (found) {\n                        break;\n                    }\n                }\n                if (index == to) {\n                    found = 1;",
                                 "                    if (seen) {\n                        break;\n                    }\n                }\n                if (index == to) {\n                    seen = 1;"),
                                ("    int found;\n", "    int found;\n    int seen;\n")])
# The type loop counted by the declared (so far unused) k: k's first web is no copy source.
_t0 = S.index(F3)
_t1 = S.index("        for (j = 0, pos = -1; j < n2; j++) {", _t0)
TL = S[_t0:_t1]
TLK = TL.replace(F3, "        for (k = 0, found = 0; k < n2; k++) {").replace("work->m_order[j]", "work->m_order[k]")
REPL["t_k_for"] = sub(ALL + [(TL, TLK)])
REPL["t_k_stmt"] = sub(ALL + [(TL, TL.replace(F3, "        found = 0;\n        for (k = 0; k < n2; k++) {").replace("work->m_order[j]", "work->m_order[k]"))])
