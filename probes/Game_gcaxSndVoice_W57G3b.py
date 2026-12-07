"""Wave 57 (agent G3): fn_8043C89C: shapes that add coalesced copies (item locals, inline range
tests, conversions); scored for graph shape by build/t/check.py, not by rows."""
SCORE = ["fn_8043C89C"]
SRC = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
NL = "\n"
i0 = SRC.index("void fn_8043C89C(GcaxListNode **list, int bank, u32 program, int key, int data) {")
i1 = SRC.index(NL + "}" + NL, i0) + 3
FN = SRC[i0:i1]
def sub(pairs, extra=None):
    f = FN
    for a, b in pairs:
        assert a in f, a
        f = f.replace(a, b, 1)
    r = [(FN, f)]
    if extra:
        r.append(("#pragma opt_propagation off\nvoid fn_8043C89C(", extra + "#pragma opt_propagation off\nvoid fn_8043C89C("))
    return r
STEP = ("                    if (next != NULL && next->m_item != NULL) {\n"
        "                        fn_8043CA7C(bank, (GcaxVoice *)next->m_item, layer, table, region, key,\n"
        "                                    first, data);\n"
        "                    }\n")
DECL = "    GcaxLayer *layer;\n"
REPL = {"base": []}
REPL["item_void"] = sub([(DECL, DECL + "    void *item;\n"), (STEP,
    "                    if (next != NULL) {\n"
    "                        item = next->m_item;\n"
    "                        if (item != NULL) {\n"
    "                            fn_8043CA7C(bank, (GcaxVoice *)item, layer, table, region, key, first,\n"
    "                                        data);\n"
    "                        }\n"
    "                    }\n")])
REPL["item_voice"] = sub([(DECL, DECL + "    GcaxVoice *voice;\n"), (STEP,
    "                    if (next != NULL) {\n"
    "                        voice = (GcaxVoice *)next->m_item;\n"
    "                        if (voice != NULL) {\n"
    "                            fn_8043CA7C(bank, voice, layer, table, region, key, first, data);\n"
    "                        }\n"
    "                    }\n")])
REPL["item_cond"] = sub([(DECL, DECL + "    void *item;\n"), (STEP,
    "                    if (next != NULL && (item = next->m_item) != NULL) {\n"
    "                        fn_8043CA7C(bank, (GcaxVoice *)item, layer, table, region, key, first,\n"
    "                                    data);\n"
    "                    }\n")])
INR = ("static inline int InRange(GcaxRegion *region, int key) {\n"
       "    return region->m_keyLow <= key && key <= region->m_keyHigh;\n}\n")
COND = "                if (region->m_keyLow <= key && key <= region->m_keyHigh) {\n"
REPL["inrange"] = sub([(COND, "                if (InRange(region, key)) {\n")], INR)
INR2 = ("static inline int InRange2(int key, GcaxRegion *region) {\n"
       "    return region->m_keyLow <= key && key <= region->m_keyHigh;\n}\n")
REPL["inrange2"] = sub([(COND, "                if (InRange2(key, region)) {\n")], INR2)
NXT = ("static inline GcaxListNode *NextNode(GcaxListNode **list, GcaxListNode *node) {\n"
       "    return fn_8043B3DC(list, node);\n}\n")
REPL["nextinl"] = sub([("next = fn_8043B3DC(list, node);", "next = NextNode(list, node);")], NXT)
RAT = ("static inline GcaxRegion *RegionAt(GcaxRegion *regions, int j) {\n"
       "    return &regions[j];\n}\n")
REPL["regionat"] = sub([("region = &regions[j];", "region = RegionAt(regions, j);")], RAT)
LAT = ("static inline GcaxLayer *LayerAt(GcaxLayer *layers, int i) {\n"
       "    return &layers[i];\n}\n")
REPL["layerat"] = sub([("layer = &layers[i];", "layer = LayerAt(layers, i);")], LAT)
