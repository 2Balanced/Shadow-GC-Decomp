"""Wave 44 (w5): fn_8049B350: the index assigned inside the test, or through a second variable
(retail tests the difference in r6 and copies it to r31 and to the first loop's counter)."""
SCORE = ["fn_8049B350"]
O = "        index = node - pipeline->nodes;\n        if (index < pipeline->numNodes - 1) {\n"
D = "            RwUInt32 *dst = (RwUInt32 *)(pipeline->nodes + RW_PIPE_GLOBAL(RwUInt32, 0x38)) + index * 32;\n"
F = "            for (i = index; i < pipeline->numNodes - 1; i++) {\n                memcpy(dst, src, 32 * sizeof(RwUInt32));"
X = ("        RwUInt32 index;\n", "        RwUInt32 index;\n        RwUInt32 at;\n")
REPL = {
  "in_if": [(O, "        if ((index = node - pipeline->nodes) < pipeline->numNodes - 1) {\n")],
  "tmp": [(O, "        at = node - pipeline->nodes;\n        index = at;\n        if (at < pipeline->numNodes - 1) {\n"), (D, D.replace("index * 32", "at * 32")), (F, F.replace("i = index", "i = at")), X],
  "tmp2": [(O, "        at = node - pipeline->nodes;\n        if (at < pipeline->numNodes - 1) {\n"), (D, D.replace("index * 32", "at * 32")), (F, "            index = at;\n" + F.replace("i = index", "i = at")), X],
  "tmp4": [(O, "        at = node - pipeline->nodes;\n        index = at;\n        if (at < pipeline->numNodes - 1) {\n"), X],
  "tmp5": [(O, "        at = node - pipeline->nodes;\n        index = at;\n        if (at < pipeline->numNodes - 1) {\n"), (F, F.replace("i = index", "i = at")), X],
}
