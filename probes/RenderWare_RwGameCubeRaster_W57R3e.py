"""Wave 57 (R3): fn_804959C0 32-bit row: the offset as the derived counter of the function-scope
`tile` (a later web of the 16-bit case's counter), `line` before `lineOffset`."""
SCORE = ["fn_804959C0"]
A = "            offset = 0;\n            rowBase = tilesPerRow * (y >> 2);\n            lineOffset = (y & 3) << 2;\n            line = dst + dstRow;\n            tileOffset = 0;\n"
INC = "                offset += 4;\n"
FROM = "                to = (u16 *)(line + offset);\n"
REPL = {}
for ek, e in (("umul", "(RwInt32)((RwUInt32)tile * 4)"), ("u4", "tile * 4u"), ("ush", "((RwUInt32)tile << 2)")):
    for ok, o in (("nl", "            tile = 0;\n            rowBase = tilesPerRow * (y >> 2);\n            line = dst + dstRow;\n            lineOffset = (y & 3) << 2;\n            tileOffset = 0;\n"),
                  ("ln", A.replace("offset = 0", "tile = 0"))):
        REPL["%s_%s" % (ek, ok)] = [(A, o), (FROM, "                to = (u16 *)(line + %s);\n" % e), (INC, "                tile++;\n")]
