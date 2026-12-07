"""Wave 56 (agent G3): fn_8043C89C: copies of one saved value through a second local (a coalesced
copy is a neighbour of every value live across it, except the value it copies)."""
SCORE = ["fn_8043C89C"]
SRC = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
NL = "\n"
i0 = SRC.index("void fn_8043C89C(GcaxListNode **list, int bank, u32 program, int key, int data) {")
i1 = SRC.index(NL + "}" + NL, i0) + 3
FN = SRC[i0:i1]
def sub(pairs):
    f = FN
    for a, b in pairs:
        assert a in f, a
        f = f.replace(a, b, 1)
    return [(FN, f)]
DECL = "    GcaxLayer *layer;" + NL + "    node = NULL;" + NL
RG = "            regions = (GcaxRegion *)((u8 *)table + GCAX_REF_OFFSET(regionRef));" + NL
LY = "        layers = (GcaxLayer *)((u8 *)table + GCAX_REF_OFFSET(layerRef));" + NL
FR = "        first = (u8 *)table + GCAX_REF_OFFSET(table->m_first);" + NL
TB = "    table = (GcaxProgramBank *)lbl_805F1404->m_programBanks[bank].m_data;" + NL
REPL = {"base": []}
for pos in ("a", "b"):
    def d(extra):
        if pos == "a":
            return (DECL, DECL.replace("    node = NULL;", extra + "    node = NULL;"))
        return ("    GcaxListNode *node;" + NL, extra + "    GcaxListNode *node;" + NL)
    REPL["rg_" + pos] = sub([d("    u8 *p;" + NL), (RG, "            p = (u8 *)table + GCAX_REF_OFFSET(regionRef);\n            regions = (GcaxRegion *)p;\n")])
    REPL["ly_" + pos] = sub([d("    u8 *p;" + NL), (LY, "        p = (u8 *)table + GCAX_REF_OFFSET(layerRef);\n        layers = (GcaxLayer *)p;\n")])
    REPL["fr_" + pos] = sub([d("    u8 *p;" + NL), (FR, "        p = (u8 *)table + GCAX_REF_OFFSET(table->m_first);\n        first = p;\n")])
    REPL["tb_" + pos] = sub([d("    GcaxProgramBank *p;" + NL), (TB, "    p = (GcaxProgramBank *)lbl_805F1404->m_programBanks[bank].m_data;\n    table = p;\n")])
