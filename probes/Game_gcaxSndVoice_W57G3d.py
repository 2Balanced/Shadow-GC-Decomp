"""Wave 57 (agent G3): fn_8043C89C: &layers[i] / &regions[j] at some uses and the named pointer at
others (common-subexpression copies are coalesced neighbours); graph read by build/t/check2.py."""
SCORE = ["fn_8043C89C"]
SRC = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
i0 = SRC.index("void fn_8043C89C(GcaxListNode **list, int bank, u32 program, int key, int data) {")
i1 = SRC.index("\n}\n", i0) + 3
FN = SRC[i0:i1]
def sub(pairs):
    f = FN
    for a, b in pairs:
        assert a in f, a
        f = f.replace(a, b, 1)
    return [(FN, f)]
LY = "            layer = &layers[i];\n"
RR = "            regionRef = layer->m_regions;\n"
RG = "                region = &regions[j];\n"
CMP = "                if (region->m_keyLow <= key && key <= region->m_keyHigh) {\n"
CALL = "fn_8043CA7C(bank, (GcaxVoice *)next->m_item, layer, table, region, key,"
NOLAYER0 = [(LY, ""), (RR, "            regionRef = layers[i].m_regions;\n")]
NOLAYER = NOLAYER0 + [(CALL, CALL.replace(", layer, ", ", &layers[i], "))]
def call(l, r): return (CALL, "fn_8043CA7C(bank, (GcaxVoice *)next->m_item, %s, table, %s, key," % (l, r))
REPL = {"base": []}
REPL["A"] = sub(NOLAYER0 + [call("&layers[i]", "&regions[j]")])
REPL["B"] = sub(NOLAYER0 + [(RG, ""), (CMP, "                if (regions[j].m_keyLow <= key && key <= regions[j].m_keyHigh) {\n                    region = &regions[j];\n"), call("&layers[i]", "region")])
REPL["D"] = sub([call("&layers[i]", "region")])
REPL["E"] = sub([(LY, ""), (RR, "            regionRef = layers[i].m_regions;\n            layer = &layers[i];\n")])
REPL["F"] = sub([call("layer", "&regions[j]")])
REPL["G"] = sub([call("&layers[i]", "&regions[j]")])
REPL["H"] = sub(NOLAYER0 + [call("&layers[i]", "region"), (RG, "                region = regions + j;\n")])
RC = ("            regionCount = GCAX_REF_COUNT(regionRef);\n"
      "            for (j = 0; j < regionCount; j++) {\n")
LC = ("        layerCount = GCAX_REF_COUNT(layerRef);\n"
      "        for (i = 0; i < layerCount; i++) {\n")
RCC = [(RC, "            for (j = 0; j < (int)GCAX_REF_COUNT(regionRef); j++) {\n")]
LCC = [(LC, "        for (i = 0; i < (int)GCAX_REF_COUNT(layerRef); i++) {\n")]
REPL["N1"] = sub(NOLAYER + RCC)
REPL["N2"] = sub(NOLAYER + LCC)
REPL["N3"] = sub(NOLAYER + RCC + LCC)
REPL["N4"] = sub(RCC)
REPL["N5"] = sub(LCC)
STEP = ("                    if (next != NULL && next->m_item != NULL) {\n"
        "                        fn_8043CA7C(bank, (GcaxVoice *)next->m_item, layer, table, region, key,\n")
DCL = "    GcaxLayer *layer;\n"
def item(decl, cond, arg):
    return [(DCL, DCL + decl), (STEP.replace(", layer, ", ", &layers[i], "), "                    if (" + cond + ") {\n"
             "                        fn_8043CA7C(bank, " + arg + ", &layers[i], table, region, key,\n")]
REPL["I1"] = sub(NOLAYER + item("    void *item;\n", "next != NULL && (item = next->m_item) != NULL", "(GcaxVoice *)item"))
REPL["I2"] = sub(NOLAYER + item("    u32 item;\n", "next != NULL && (item = (u32)next->m_item) != 0", "(GcaxVoice *)item"))
REPL["I3"] = sub(NOLAYER + item("    GcaxVoice *voice;\n", "next != NULL && (voice = (GcaxVoice *)next->m_item) != NULL", "voice"))
REPL["I4"] = sub(NOLAYER + item("", "next != NULL && next->m_item != NULL", "(GcaxVoice *)next->m_item"))
REPL["I5"] = sub(NOLAYER + item("", "next != NULL && next->m_item != NULL", "next->m_item"))
REPL["I6"] = sub(NOLAYER + item("", "next != NULL && next->m_item", "(GcaxVoice *)next->m_item"))
REPL["I7"] = sub(NOLAYER + item("", "next && next->m_item", "(GcaxVoice *)next->m_item"))
LYS = "        layers = (GcaxLayer *)((u8 *)table + GCAX_REF_OFFSET(layerRef));\n"
RGS = "            regions = (GcaxRegion *)((u8 *)table + GCAX_REF_OFFSET(regionRef));\n"
LEXP = "((GcaxLayer *)((u8 *)table + GCAX_REF_OFFSET(layerRef)))"
REXP = "((GcaxRegion *)((u8 *)table + GCAX_REF_OFFSET(regionRef)))"
L1 = [(LYS, ""), (RR, "            regionRef = %s[i].m_regions;\n" % LEXP), (LY, "")]
def callL(l): return (CALL, "fn_8043CA7C(bank, (GcaxVoice *)next->m_item, %s, table, region, key," % l)
REPL["L1"] = sub(L1 + [callL("&%s[i]" % LEXP)])
REPL["L2"] = sub(NOLAYER0 + [callL("&%s[i]" % LEXP)])
REPL["R1"] = sub(NOLAYER0 + [(RGS, ""), (RG, "                region = &%s[j];\n" % REXP), callL("&layers[i]")])
REPL["LR1"] = sub(L1 + [(RGS, ""), (RG, "                region = &%s[j];\n" % REXP), callL("&%s[i]" % LEXP)])
ANCH = "#pragma opt_propagation off\nvoid fn_8043C89C("
assert ANCH in SRC
LI = ("static inline void *ListItem(GcaxListNode *node) {\n    return node->m_item;\n}\n")
def withinl(inl, r): return r + [(ANCH, inl + ANCH)]
REPL["T1"] = withinl(LI, sub(NOLAYER + item("", "next != NULL && ListItem(next) != NULL", "(GcaxVoice *)ListItem(next)")))
REPL["T2"] = withinl(LI, sub(NOLAYER + item("    GcaxVoice *voice;\n", "next != NULL && (voice = (GcaxVoice *)ListItem(next)) != NULL", "voice")))
LV = ("static inline GcaxVoice *NodeVoice(GcaxListNode *node) {\n    return (GcaxVoice *)node->m_item;\n}\n")
REPL["T3"] = withinl(LV, sub(NOLAYER + item("", "next != NULL && NodeVoice(next) != NULL", "NodeVoice(next)")))
U_RC = [("    int regionCount;\n", "    u32 regionCount;\n"),
        ("            for (j = 0; j < regionCount; j++) {\n", "            for (j = 0; j < (int)regionCount; j++) {\n")]
U_LC = [("    int layerCount;\n", "    u32 layerCount;\n"),
        ("        for (i = 0; i < layerCount; i++) {\n", "        for (i = 0; i < (int)layerCount; i++) {\n")]
REPL["U1"] = sub(NOLAYER + U_RC)
REPL["U2"] = sub(NOLAYER + U_LC)
REPL["U3"] = sub(NOLAYER + U_RC + U_LC)
REPL["U4"] = sub(U_RC)
REPL["U5"] = sub(U_LC)
REPL["U6"] = sub(U_RC + U_LC)
import itertools as _it
DECLS = {"j": "    int j;\n", "rc": "    int regionCount;\n", "i": "    int i;\n", "lc": "    int layerCount;\n"}
NAMEOF = {"j": "j", "rc": "regionCount", "i": "i", "lc": "layerCount"}
for combo in _it.product(("int", "s32"), repeat=4):
    if combo == ("int",) * 4:
        continue
    pairs = []
    for (k, d), t in zip(DECLS.items(), combo):
        if t != "int":
            pairs.append((d, "    %s %s;\n" % (t, NAMEOF[k])))
    tag = "".join("x" if t == "int" else "L" for t in combo)
    REPL["S_" + tag] = sub(NOLAYER + pairs)
    REPL["SB_" + tag] = sub(pairs)
FST = "        first = (u8 *)table + GCAX_REF_OFFSET(table->m_first);\n"
CALLN = "fn_8043CA7C(bank, (GcaxVoice *)next->m_item, &layers[i], table, region, key,\n                                    first, data);"
FEXP = "(u8 *)table + GCAX_REF_OFFSET(table->m_first)"
REPL["X1"] = sub(NOLAYER + [(FST, ""), (CALLN, CALLN.replace("first, data", FEXP + ", data"))])
REPL["X2"] = sub(NOLAYER + [(CALLN, CALLN.replace("first, data", FEXP + ", data"))])
REPL["X3"] = sub(NOLAYER + [(CALLN, CALLN.replace("table, region", "(GcaxProgramBank *)lbl_805F1404->m_programBanks[bank].m_data, region"))])
