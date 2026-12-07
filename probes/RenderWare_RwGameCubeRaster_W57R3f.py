"""Wave 57 (R3): fn_804959C0 32-bit row: the offset as a derived counter of the function-scope `tile`
(a later web of the 16-bit case's counter), `line` before `lineOffset`; spellings."""
SCORE = ["fn_804959C0"]
A = "            offset = 0;\n            rowBase = tilesPerRow * (y >> 2);\n            lineOffset = (y & 3) << 2;\n            line = dst + dstRow;\n            tileOffset = 0;\n"
NL = "            tile = 0;\n            rowBase = tilesPerRow * (y >> 2);\n            line = dst + dstRow;\n            lineOffset = (y & 3) << 2;\n            tileOffset = 0;\n"
INC = "                to[1] = *(u16 *)(src + (at + 0x20));\n                offset += 4;\n"
INC2 = "                to[1] = *(u16 *)(src + (at + 0x20));\n                tile++;\n"
FROM = "                to = (u16 *)(line + offset);\n"
V = {
    "umul": "                to = (u16 *)(line + (RwInt32)((RwUInt32)tile * 4));\n",
    "a": "                to = (u16 *)(line + (RwUInt32)tile * 4);\n",
    "f": "                to = (u16 *)(line + (RwInt32)(tile * 4u));\n",
    "g": "                to = (u16 *)(line + (RwInt32)((RwUInt32)tile << 2));\n",
}
REPL = {}
for k, v in V.items():
    REPL[k] = [(A, NL), (FROM, v), (INC, INC2)]
    REPL[k + "_ln"] = [(A, A.replace("offset = 0", "tile = 0")), (FROM, v), (INC, INC2)]
