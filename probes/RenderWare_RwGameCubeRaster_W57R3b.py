"""Wave 57 (R3): fn_8049572C 32-bit row: the offset as a derived counter of a dead basic counter
held in a REUSED variable (the function-scope `tile`, which the 16-bit case already used: wave 56
R2 found a derived counter starts as `mr` of the counter's zero only when the counter's variable
had an earlier web); the mr would be coalesced and the li free it in the first pass."""
SCORE = ["fn_8049572C"]
A = "            offset = 0;\n"
INC = "                offset += 4;\n"
FROM = "                from = (u16 *)(line + offset);\n"
RLN = "            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n"
RNL = "            line = src + srcRow;\n            lineOffset = (y & 3) << 2;\n"
REPL = {}
for vk, var in (("t", "tile"), ("s", "srcRow")):
    for ek, e in (("sh", "(%s << 2)"), ("mul", "%s * 4"), ("umul", "(RwInt32)((RwUInt32)%s * 4)")):
        for ok, o in (("ln", RLN), ("nl", RNL)):
            if var == "srcRow":
                continue
            REPL["%s_%s_%s" % (vk, ek, ok)] = [(A, "            %s = 0;\n" % var),
                                               (FROM, "                from = (u16 *)(line + %s);\n" % (e % var)),
                                               (INC, "                %s++;\n" % var), (RLN, o)]
# the same with the counter's zero placed after the row values
for ek, e in (("sh", "(tile << 2)"), ("mul", "tile * 4")):
    for ok, o in (("ln", RLN), ("nl", RNL)):
        REPL["tl_%s_%s" % (ek, ok)] = [(A, ""), (RLN, o + "            tile = 0;\n"),
                                       (FROM, "                from = (u16 *)(line + %s);\n" % e),
                                       (INC, "                tile++;\n")]
