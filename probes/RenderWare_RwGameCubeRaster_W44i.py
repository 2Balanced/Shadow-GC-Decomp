"""Wave 44 (w5): fn_8049572C, 32-bit case: the zeros chained (something in the block depends on
retail's `li r5,0`, or the scheduler would not lift it to the top)."""
SCORE = ["fn_8049572C"]
I0 = "            offset = 0;\n            rowBase = tilesPerRow * (y >> 2);\n            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n            tileOffset = 0;\n            for (x = 0; x < width; x++) {"
R = "            rowBase = tilesPerRow * (y >> 2);\n            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n"
REPL = {
    "to": [(I0, R + "            tileOffset = offset = 0;\n            for (x = 0; x < width; x++) {")],
    "ot": [(I0, R + "            offset = tileOffset = 0;\n            for (x = 0; x < width; x++) {")],
    "xo": [(I0, R + "            tileOffset = 0;\n            for (x = offset = 0; x < width; x++) {")],
    "ox": [(I0, R + "            tileOffset = 0;\n            for (offset = x = 0; x < width; x++) {")],
    "xto": [(I0, R + "            for (x = tileOffset = offset = 0; x < width; x++) {")],
    "t_eq_o": [(I0, "            offset = 0;\n" + R + "            tileOffset = offset;\n            for (x = 0; x < width; x++) {")],
    "x_eq_o": [(I0, "            offset = 0;\n" + R + "            tileOffset = 0;\n            for (x = offset; x < width; x++) {")],
    "o_eq_x": [(I0, R + "            tileOffset = 0;\n            for (x = 0, offset = x; x < width; x++) {")],
    "from0": [(I0, "            offset = 0;\n" + R + "            from = (u16 *)(line + offset);\n            tileOffset = 0;\n            for (x = 0; x < width; x++) {")],
}
