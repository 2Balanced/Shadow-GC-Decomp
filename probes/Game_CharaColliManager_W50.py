"""Wave 50 (agent L4): fn_800C6C80, register order. Traced: colsim wants found (v36) numbered above
the collider and moved (v38) above i; kind (v46) is pushed by cost here but coloured r27 in retail."""
SCORE = ["fn_800C6C80"]
TOP = "    UnkResultIter_8001EDFC rnext;\n    for (int i = 0; i < manager->m_count; i++) {\n"
K = "        s32 kind = i;\n"
MV = "            bool moved = false;\n"
FD = "                    bool found = false;\n"
V = {
    "k_u32": [(K, "        u32 kind = i;\n")],
    "k_int": [(K, "        int kind = i;\n")],
    "k_const": [(K, "        const s32 kind = i;\n")],
    "k_constu": [(K, "        const u32 kind = i;\n")],
    "k_none": [(K, ""), ("Get(j, kind)", "Get(j, i)")],
    "k_top": [(TOP, "    UnkResultIter_8001EDFC rnext;\n    s32 kind;\n    for (int i = 0; i < manager->m_count; i++) {\n"), (K, "        kind = i;\n")],
    "mv_top": [(TOP, "    UnkResultIter_8001EDFC rnext;\n    bool moved;\n    for (int i = 0; i < manager->m_count; i++) {\n"), (MV, "            moved = false;\n")],
    "mv_first": [("    ColliList::iterator it;\n    ColliList::iterator it2;\n", "    bool moved;\n    ColliList::iterator it;\n    ColliList::iterator it2;\n"), (MV, "            moved = false;\n")],
    "i_top": [(TOP, "    UnkResultIter_8001EDFC rnext;\n    int i;\n    for (i = 0; i < manager->m_count; i++) {\n")],
}
REPL = {"base": []}
for n, r in V.items():
    REPL[n] = r
import itertools
for a, b in itertools.combinations(["k_u32", "k_int", "k_top", "mv_top", "mv_first", "k_none"], 2):
    if a.startswith("k_") and b.startswith("k_"):
        continue
    if a.startswith("mv") and b.startswith("mv"):
        continue
    REPL[a + "+" + b] = V[a] + V[b]
