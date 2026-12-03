"""Wave 50 (S1): fn_8049572C 32-bit case, `li offset,0` order: zero chains that give the li a copy
successor in the pre-allocation pass ("frees 1"), with line before lineOffset."""
SCORE = ["fn_8049572C"]
A = """            offset = 0;
            rowBase = tilesPerRow * (y >> 2);
            lineOffset = (y & 3) << 2;
            line = src + srcRow;
            tileOffset = 0;
            for (x = 0; x < width; x++) {
                if ((x & 3) == 0) tileOffset = (rowBase + (x >> 2)) << 4;
                at = (tileOffset << 2) + ((lineOffset + (x & 3)) << 1);
                from = (u16 *)(line + offset);"""
def v(pre, mid, post, hdr="for (x = 0; x < width; x++) {"):
    return A.replace("            offset = 0;\n", pre).replace("            tileOffset = 0;\n", post).replace(
        "            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n", mid).replace("for (x = 0; x < width; x++) {", hdr)
RLN = "            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n"
RNL = "            line = src + srcRow;\n            lineOffset = (y & 3) << 2;\n"
REPL = {}
for mk, m in (("ln", RLN), ("nl", RNL)):
    REPL["to_" + mk] = [(A, v("", m, "            tileOffset = offset = 0;\n"))]
    REPL["ot_" + mk] = [(A, v("", m, "            offset = tileOffset = 0;\n"))]
    REPL["ot0_" + mk] = [(A, v("            offset = tileOffset = 0;\n", m, ""))]
    REPL["xo_" + mk] = [(A, v("", m, "            tileOffset = 0;\n", "for (x = offset = 0; x < width; x++) {"))]
    REPL["ox_" + mk] = [(A, v("", m, "            tileOffset = 0;\n", "for (offset = x = 0; x < width; x++) {"))]
    REPL["xto_" + mk] = [(A, v("", m, "", "for (x = tileOffset = offset = 0; x < width; x++) {"))]
    REPL["base_" + mk] = [(A, v("            offset = 0;\n", m, "            tileOffset = 0;\n"))]

# derived counters: the offset written as a function of x
B0 = "                from = (u16 *)(line + offset);\n"
INC = "                offset += 4;\n"
for mk, m in (("ln", RLN), ("nl", RNL)):
    for k, e in (("x4", "x * 4"), ("xs2", "(x << 2)"), ("x8s1", "((x << 3) >> 1)"), ("x8d2", "((RwUInt32)(x << 3) >> 1)"),
                 ("x4u", "(RwUInt32)(x * 4)"), ("x2x2", "(x * 2) * 2"), ("x16s2", "((x << 4) >> 2)")):
        REPL["d%s_%s" % (k, mk)] = [(A, v("", m, "            tileOffset = 0;\n")), (B0, "                from = (u16 *)(line + %s);\n" % e), (INC, "")]

# two derived counters of x with the same zero (the loop optimizer writes the second as a copy of
# the first, as in the 4-bit case): the li frees the copy in the first pass
U2 = "                *(u16 *)(dst + at) = from[0];\n                *(u16 *)(dst + (at + 0x20)) = from[1];\n"
for mk, m in (("ln", RLN), ("nl", RNL)):
    REPL["two_a_" + mk] = [(A, v("", m, "            tileOffset = 0;\n")), (B0, "                from = (u16 *)(line + (RwUInt32)(x * 4));\n"), (INC, ""),
        (U2, "                *(u16 *)(dst + at) = from[0];\n                *(u16 *)(dst + (at + 0x20)) = *(u16 *)(line + (x << 2) + 2);\n")]
    REPL["two_b_" + mk] = [(A, v("", m, "            tileOffset = 0;\n")), (B0, "                from = (u16 *)(line + (RwUInt32)(x * 4));\n"), (INC, ""),
        (U2, "                *(u16 *)(dst + at) = from[0];\n                *(u16 *)(dst + (at + 0x20)) = ((u16 *)(line + (RwUInt32)(x << 2)))[1];\n")]
    REPL["two_c_" + mk] = [(A, v("", m, "            tileOffset = 0;\n")), (B0, "                from = (u16 *)(line + offset);\n"),
        (U2, "                *(u16 *)(dst + at) = from[0];\n                *(u16 *)(dst + (at + 0x20)) = *(u16 *)(line + (RwUInt32)(x * 4) + 2);\n")]

# round 2: the zero formed from a value, so that a folded leftover gives the li a dead successor in
# the first pass ("frees 1"), deleted by the allocator
for mk, m in (("ln", RLN), ("nl", RNL)):
    for k, e in (("ya0", "y & 0"), ("ymy", "y - y"), ("sa0", "srcRow & 0"), ("ym0", "(y & 0x7FFFFFFF) * 0"),
                 ("u8", "(RwInt32)(u8)(y & 0x100)"), ("sh", "(y >> 31) & 0")):
        REPL["z%s_%s" % (k, mk)] = [(A, v("            offset = %s;\n" % e, m, "            tileOffset = 0;\n"))]
