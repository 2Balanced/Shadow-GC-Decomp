"""Wave 43: fn_801E2878's count store with named copies (the ArkCannon lever) under copy
propagation or dead assignments off (the pragmas around the getter that inlines the constructor)."""
SCORE = ["fn_801E2878"]
FD = 'extern "C" UnkFileIndex_801E2878 *fn_801E2878(void) {'
ND = 'extern "C" UnkFileIndex_801E2878 *fn_801E2844(void) {'
ST = "        lbl_80583AF8.m_count = count;\n"
LOOP = "        for (int i = 25; i >= 0; i--) {\n"
V = {
  "ncopy": [(ST, "        s32 n = count;\n        lbl_80583AF8.m_count = n;\n")],
  "tptr": [(ST, "        UnkFileTable_80583AF8 *table = &lbl_80583AF8;\n        table->m_count = count;\n")],
  "tref": [(ST, "        UnkFileTable_80583AF8 &table = lbl_80583AF8;\n        table.m_count = count;\n")],
  "icopy": [(LOOP, "        int start = 25;\n        for (int i = start; i >= 0; i--) {\n")],
  "pcount": [(ST, "        s32 *last = &lbl_80583AF8.m_count;\n        *last = count;\n")],
}
REPL = {}
for k, v in V.items():
    for pn, p in (("n", None), ("p", "opt_propagation"), ("d", "opt_dead_assignments")):
        extra = [] if p is None else [(FD, "#pragma %s off\n" % p + FD), (ND, "#pragma %s reset\n" % p + ND)]
        REPL[pn + "_" + k] = v + extra
