"""Wave 57 (agent G3): fn_8043C89C on the no-layer shape: a parameter copied into a local under
opt_propagation off (a copy the allocator coalesces, live through both loops); build/t/check2.py."""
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
CMP = "                if (region->m_keyLow <= key && key <= region->m_keyHigh) {\n"
CALL = "fn_8043CA7C(bank, (GcaxVoice *)next->m_item, layer, table, region, key,"
CALL2 = "                                    first, data);"
NOLAYER = [(LY, ""), (RR, "            regionRef = layers[i].m_regions;\n"),
           (CALL, CALL.replace(", layer, ", ", &layers[i], "))]
D0 = "    GcaxListNode *node;\n"
N0 = "    node = NULL;\n"
TB = "    table = (GcaxProgramBank *)lbl_805F1404->m_programBanks[bank].m_data;\n"
STEPC = "fn_8043B3DC(list, node)"
OL = "        for (i = 0; i < layerCount; i++) {\n"
REPL = {"base": []}
def cp(decl, init, uses, where=N0):
    r = [(D0, D0 + decl)]
    if where == N0: r.append((N0, init + N0))
    else: r.append((where, where + init))
    return sub(NOLAYER + r + uses)
CALLN = CALL.replace(", layer, ", ", &layers[i], ")
REPL["PK"] = cp("    int k;\n", "    k = key;\n",
    [(CMP, CMP.replace("<= key && key <=", "<= k && k <=")), (CALLN, CALLN.replace("key,", "k,"))])
REPL["PD"] = cp("    int d;\n", "    d = data;\n", [(CALL2, CALL2.replace("data", "d"))])
REPL["PB"] = cp("    int b;\n", "    b = bank;\n", [(TB, TB.replace("[bank]", "[b]")), (CALLN, CALLN.replace("(bank,", "(b,"))])
REPL["PB2"] = cp("    int b;\n", "    b = bank;\n", [(CALLN, CALLN.replace("(bank,", "(b,"))], where=TB)
REPL["PL"] = cp("    GcaxListNode **head;\n", "    head = list;\n", [(STEPC, "fn_8043B3DC(head, node)")])
REPL["PKo"] = cp("    int k;\n", "        k = key;\n",
    [(CMP, CMP.replace("<= key && key <=", "<= k && k <=")), (CALLN, CALLN.replace("key,", "k,"))], where=OL.replace("        for", "        for", 1) and "        layerCount = GCAX_REF_COUNT(layerRef);\n")
REPL["PDo"] = cp("    int d;\n", "        d = data;\n", [(CALL2, CALL2.replace("data", "d"))], where="        layerCount = GCAX_REF_COUNT(layerRef);\n")
# An item copied into a voice local inside the test (a copy whose source is live where all 17 are).
STEP = ("                    if (next != NULL && next->m_item != NULL) {\n"
        "                        fn_8043CA7C(bank, (GcaxVoice *)next->m_item, &layers[i], table, region, key,\n")
def step(decl, body):
    return sub(NOLAYER + [(D0, D0 + decl), (STEP, body)])
REPL["V1"] = step("    void *item;\n    GcaxVoice *voice;\n",
    "                    if (next != NULL && (item = next->m_item) != NULL) {\n"
    "                        voice = item;\n"
    "                        fn_8043CA7C(bank, voice, &layers[i], table, region, key,\n")
REPL["V1b"] = step("    void *item;\n    GcaxVoice *voice;\n",
    "                    if (next != NULL && (item = next->m_item) != NULL) {\n"
    "                        voice = (GcaxVoice *)item;\n"
    "                        fn_8043CA7C(bank, voice, &layers[i], table, region, key,\n")
REPL["V1c"] = step("    GcaxVoice *voice;\n",
    "                    if (next != NULL && next->m_item != NULL) {\n"
    "                        voice = (GcaxVoice *)next->m_item;\n"
    "                        fn_8043CA7C(bank, voice, &layers[i], table, region, key,\n")
ANCH = "#pragma opt_propagation off\nvoid fn_8043C89C("
assert ANCH in SRC
WR = ("static inline void PlayVoice(GcaxVoice *voice, int bank, GcaxLayer *layer, GcaxProgramBank *table,\n"
      "                             GcaxRegion *region, int key, u8 *first, int data) {\n"
      "    fn_8043CA7C(bank, voice, layer, table, region, key, first, data);\n}\n")
def withinl(inl, r): return r + [(ANCH, inl + ANCH)]
CALLFULL = ("                        fn_8043CA7C(bank, (GcaxVoice *)next->m_item, &layers[i], table, region, key,\n"
            "                                    first, data);\n")
REPL["V2"] = withinl(WR, sub(NOLAYER + [(CALLFULL,
    "                        PlayVoice((GcaxVoice *)next->m_item, bank, &layers[i], table, region, key,\n"
    "                                  first, data);\n")]))
WR3 = ("static inline void PlayVoice(GcaxListNode *node, int bank, GcaxLayer *layer, GcaxProgramBank *table,\n"
       "                             GcaxRegion *region, int key, u8 *first, int data) {\n"
       "    fn_8043CA7C(bank, (GcaxVoice *)node->m_item, layer, table, region, key, first, data);\n}\n")
REPL["V3"] = withinl(WR3, sub(NOLAYER + [(CALLFULL,
    "                        PlayVoice(next, bank, &layers[i], table, region, key, first, data);\n")]))
# The table as a byte pointer of its own (base) next to the typed pointer: two copy-related values
# both live through the loops.
TBL = "(u8 *)table + "
IFT = "    if (table != NULL && GCAX_REF_COUNT(table->m_programs) > program) {\n"
PRG = "        programs = (GcaxTableRef *)((u8 *)table + GCAX_REF_OFFSET(table->m_programs));\n"
FS = "        first = (u8 *)table + GCAX_REF_OFFSET(table->m_first);\n"
LYS = "        layers = (GcaxLayer *)((u8 *)table + GCAX_REF_OFFSET(layerRef));\n"
RGS = "            regions = (GcaxRegion *)((u8 *)table + GCAX_REF_OFFSET(regionRef));\n"
BD = "    u8 *base;\n"
def based(lines):
    return [(l, l.replace(TBL, "base + ")) for l in lines]
REPL["C1"] = sub(NOLAYER + [(D0, D0 + BD), (TB, TB + "    base = (u8 *)table;\n")] + based([PRG, FS, LYS, RGS]))
REPL["C2"] = sub(NOLAYER + [(D0, D0 + BD), (IFT, IFT + "        base = (u8 *)table;\n")] + based([PRG, FS, LYS, RGS]))
REPL["C3"] = sub(NOLAYER + [(D0, D0 + BD), (IFT, IFT + "        base = (u8 *)table;\n")] + based([RGS]))
REPL["C4"] = sub(NOLAYER + [(D0, D0 + BD), (TB, "    base = (u8 *)lbl_805F1404->m_programBanks[bank].m_data;\n    table = (GcaxProgramBank *)base;\n")] + based([PRG, FS, LYS, RGS]))
REPL["C5"] = sub(NOLAYER + [(D0, D0 + BD), (IFT, IFT + "        base = (u8 *)table;\n")] + based([LYS, RGS]))
REPL["C6"] = sub(NOLAYER + [(D0, D0 + BD), (LYS, "        base = (u8 *)table;\n" + LYS)] + based([LYS, RGS]))
# A parameter copied into a local used at some of its uses only (both live through the loops).
REPL["K2"] = cp("    int k;\n", "    k = key;\n", [(CALLN, CALLN.replace("key,", "k,"))])
REPL["K3"] = cp("    int k;\n", "    k = key;\n", [(CMP, CMP.replace("<= key && key <=", "<= k && k <="))])
REPL["D2"] = cp("    GcaxListNode **head;\n", "    head = list;\n", [(STEPC, "fn_8043B3DC(head, node)")], where="        layerCount = GCAX_REF_COUNT(layerRef);\n")
# The region pointer through a second local (a copy whose destination is live out of its block).
RGN = "                region = &regions[j];\n"
REPL["RC1"] = sub(NOLAYER + [(D0, D0 + "    GcaxRegion *r;\n"), (RGN, "                r = &regions[j];\n                region = r;\n")])
REPL["RC2"] = sub(NOLAYER + [(D0, D0 + "    GcaxRegion *r;\n"), (RGN, "                r = &regions[j];\n                region = r;\n"),
                             (CMP, CMP.replace("region->", "r->"))])
REPL["RC3"] = sub(NOLAYER + [(D0, D0 + "    GcaxRegion *r;\n"), (RGN, "                region = &regions[j];\n                r = region;\n"),
                             (CALLN, CALLN.replace("table, region,", "table, r,"))])
# The layer array written out in the outer loop's read while the call uses the local: an
# outer-loop invariant hoisted and matched with `layers` (a copy live through both loops).
LEXP = "((GcaxLayer *)((u8 *)table + GCAX_REF_OFFSET(layerRef)))"
REXP = "((GcaxRegion *)((u8 *)table + GCAX_REF_OFFSET(regionRef)))"
RRN = "            regionRef = layers[i].m_regions;\n"
REPL["L3"] = sub(NOLAYER + [(RRN, "            regionRef = %s[i].m_regions;\n" % LEXP)])
REPL["L4"] = sub(NOLAYER + [(RGN, "                region = &%s[j];\n" % REXP)])
REPL["L5"] = sub(NOLAYER + [(RRN, "            regionRef = %s[i].m_regions;\n" % LEXP), (RGN, "                region = &%s[j];\n" % REXP)])
REPL["L6"] = sub(NOLAYER + [(CMP, CMP.replace("region->m_keyLow", "%s[j].m_keyLow" % REXP))])
# Optimizer pragmas on the no-layer shape.
PRAGS = {"lt": "opt_lifetimes", "cs": "opt_common_subs", "li": "opt_loop_invariants",
         "sr": "opt_strength_reduction", "da": "opt_dead_assignments", "dc": "opt_dead_code"}
for k, p in PRAGS.items():
    REPL["G_" + k] = sub(NOLAYER) + [(ANCH, "#pragma %s off\n" % p + ANCH)]
REPL["G_on"] = sub(NOLAYER) + [(ANCH, "#pragma opt_propagation on\nvoid fn_8043C89C(")]
