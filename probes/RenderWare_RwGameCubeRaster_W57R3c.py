"""Wave 57 (R3): fn_8049572C 32-bit row: the offset as a derived counter `(RwInt32)((RwUInt32)tile * 4)`
of the dead basic counter `tile` (function scope, the 16-bit case's earlier web), with the row's
`line` set before `lineOffset` in the 32-bit case only."""
SCORE = ["fn_8049572C"]
A = "            offset = 0;\n"
INC = "                offset += 4;\n"
FROM = "                from = (u16 *)(line + offset);\n"
RLN = "            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n            tileOffset = 0;\n"
RNL = "            line = src + srcRow;\n            lineOffset = (y & 3) << 2;\n            tileOffset = 0;\n"
REPL = {}
for ek, e in (("umul", "(RwInt32)((RwUInt32)tile * 4)"), ("umul2", "(RwInt32)(tile * 4u)"),
              ("ush", "(RwInt32)((RwUInt32)tile << 2)")):
    for ok, o in (("ln", RLN), ("nl", RNL)):
        REPL["%s_%s" % (ek, ok)] = [(A, "            tile = 0;\n"),
                                    (FROM, "                from = (u16 *)(line + %s);\n" % e),
                                    (INC, "                tile++;\n"), (RLN, o)]
