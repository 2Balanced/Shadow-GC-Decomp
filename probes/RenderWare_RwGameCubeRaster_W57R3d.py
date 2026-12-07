"""Wave 57 (R3): which forms of the 32-bit row's offset add a compiler temporary (@N count of the
function's jump table, retail @136): the casts alone, a derived counter of x, of tile."""
SCORE = ["fn_8049572C"]
A = "            offset = 0;\n"
INC = "                offset += 4;\n"
FROM = "                from = (u16 *)(line + offset);\n"
RLN = "            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n            tileOffset = 0;\n"
RNL = "            line = src + srcRow;\n            lineOffset = (y & 3) << 2;\n            tileOffset = 0;\n"
REPL = {
    "cast": [(FROM, "                from = (u16 *)(line + (RwInt32)(RwUInt32)offset);\n")],
    "dx4u": [(A, ""), (FROM, "                from = (u16 *)(line + (RwInt32)((RwUInt32)x * 4));\n"), (INC, "")],
    "tile_off": [(A, "            tile = 0;\n"), (FROM, "                from = (u16 *)(line + (RwInt32)((RwUInt32)tile * 4));\n"),
                 (INC, "                tile++;\n"), (RLN, RNL)],
    "own_k": [(A, "            k = 0;\n"), ("        RwInt32 at;\n", "        RwInt32 at;\n        RwInt32 k;\n"),
              (FROM, "                from = (u16 *)(line + (RwInt32)((RwUInt32)k * 4));\n"),
              (INC, "                k++;\n"), (RLN, RNL)],
    "nl_only": [(RLN, RNL)],
}
