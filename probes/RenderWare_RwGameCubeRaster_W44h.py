"""Wave 44 (w5): fn_8049572C, 32-bit case: where the offset is stepped and reset (retail's order
says `offset = 0` is emitted in place, right behind the row base, not with the loop's other zeros)."""
SCORE = ["fn_8049572C"]
I0 = "            offset = 0;\n            rowBase = tilesPerRow * (y >> 2);\n            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n"
I1 = "            rowBase = tilesPerRow * (y >> 2);\n            offset = 0;\n            line = src + srcRow;\n            lineOffset = (y & 3) << 2;\n"
F = "            for (x = 0; x < width; x++) {"
INC = "                offset += 4;\n"
END = "            srcRow += stride;\n        }\n        break;\n    }\n    case 24:"
REPL = {
    "forinc": [(I0, I1), (F, "            for (x = 0; x < width; x++, offset += 4) {"), (INC, "")],
    "forinc2": [(I0, I1), (F, "            for (x = 0; x < width; offset += 4, x++) {"), (INC, "")],
    "inc_first": [(I0, I1), (INC, ""), ("                from = (u16 *)(line + offset);\n", "                from = (u16 *)(line + offset);\n                offset += 4;\n")],
    "post": [(I0, I1), (INC, ""), ("                from = (u16 *)(line + offset);\n", "                from = (u16 *)(line + (offset += 4) - 4);\n")],
    "reset_end": [(I0, I1.replace("            offset = 0;\n", "")), ("        for (y = 0, srcRow = 0; y < height; y++) {\n            rowBase = tilesPerRow * (y >> 2);\n            line = src + srcRow;\n            lineOffset = (y & 3) << 2;\n            tileOffset = 0;",
                  "        offset = 0;\n        for (y = 0, srcRow = 0; y < height; y++) {\n            rowBase = tilesPerRow * (y >> 2);\n            line = src + srcRow;\n            lineOffset = (y & 3) << 2;\n            tileOffset = 0;"),
                  (END, "            srcRow += stride;\n            offset = 0;\n        }\n        break;\n    }\n    case 24:")],
    "while": [(I0, I1 + "            x = 0;\n"), (F, "            while (x < width) {"), (INC, "                offset += 4;\n                x++;\n")],
    "i1": [(I0, I1)],
    "tile_first": [(I0, "            tileOffset = 0;\n" + I1), ("            tileOffset = 0;\n            for (x = 0", "            for (x = 0")],
}
