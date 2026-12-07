"""Wave 54 (R3): fn_8049572C 32-bit row: the offset as a derived counter of a dead basic counter
(the loop optimizer's li + mr, the mr coalesced: the li frees it in the first pass)."""
SCORE = ["fn_8049572C"]
A = "            offset = 0;\n"
INC = "                offset += 4;\n"
FROM = "                from = (u16 *)(line + offset);\n"
DECL = "        RwInt32 offset;\n        RwInt32 srcRow;\n        u16 *from;\n"
REPL = {
 # k is a second basic counter, offset derived from it
 "k4": [(DECL, DECL + "        RwInt32 k;\n"), (A, "            k = 0;\n"), (FROM, "                from = (u16 *)(line + (k << 2));\n"), (INC, "                k++;\n")],
 "k4m": [(DECL, DECL + "        RwInt32 k;\n"), (A, "            k = 0;\n"), (FROM, "                from = (u16 *)(line + k * 4);\n"), (INC, "                k++;\n")],
 "k4u": [(DECL, DECL + "        RwUInt32 k;\n"), (A, "            k = 0;\n"), (FROM, "                from = (u16 *)(line + (RwInt32)(k * 4));\n"), (INC, "                k++;\n")],
 "xo2": [(A, ""), (FROM, "                offset = x << 2;\n                from = (u16 *)(line + offset);\n"), (INC, "")],
 "kk": [(DECL, DECL + "        RwInt32 k;\n"), (A, "            k = 0;\n            offset = 0;\n"), (FROM, "                from = (u16 *)(line + offset);\n"), (INC, "                offset = (k += 4);\n")],
 "o8": [(A, "            offset = 0;\n"), (FROM, "                from = (u16 *)(line + (offset >> 1));\n"), (INC, "                offset += 8;\n")],
}
