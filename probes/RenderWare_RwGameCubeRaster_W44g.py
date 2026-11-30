"""Wave 44 (w5): fn_8049572C, 32-bit case: the offset declared with its initializer inside the row
loop's block, the row set-up through initializers, the x loop as while."""
SCORE = ["fn_8049572C"]
A = "        RwInt32 offset;\n        RwInt32 srcRow;\n"
B = "            offset = 0;\n            rowBase = tilesPerRow * (y >> 2);\n"
REPL = {
    "blk": [(A, "        RwInt32 srcRow;\n"), (B, "            RwInt32 offset = 0;\n            rowBase = tilesPerRow * (y >> 2);\n")],
    "blk2": [(A, "        RwInt32 srcRow;\n"), (B, "            RwInt32 offset;\n            offset = 0;\n            rowBase = tilesPerRow * (y >> 2);\n")],
    "u8p": [(A, "        u8 *pixel;\n        RwInt32 srcRow;\n"), ("            offset = 0;\n            rowBase = tilesPerRow * (y >> 2);\n            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n",
            "            rowBase = tilesPerRow * (y >> 2);\n            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n            pixel = line;\n"),
            ("                from = (u16 *)(line + offset);\n", "                from = (u16 *)pixel;\n"), ("                offset += 4;\n", "                pixel += 4;\n")],
    "x4": [(B, "            rowBase = tilesPerRow * (y >> 2);\n"), ("            for (x = 0; x < width; x++) {", "            for (x = 0, offset = 0; x < width; x++, offset += 4) {"), ("                offset += 4;\n", "")],
    "x4b": [(B, "            rowBase = tilesPerRow * (y >> 2);\n"), ("            for (x = 0; x < width; x++) {", "            for (offset = 0, x = 0; x < width; x++) {")],
    "mul": [(B, "            rowBase = tilesPerRow * (y >> 2);\n"), ("                from = (u16 *)(line + offset);\n", "                offset = x * 4;\n                from = (u16 *)(line + offset);\n"), ("                offset += 4;\n", "")],
    "mulv": [(B, "            rowBase = tilesPerRow * (y >> 2);\n"), ("                from = (u16 *)(line + offset);\n", "                offset = x << 2;\n                from = (u16 *)(line + offset);\n"), ("                offset += 4;\n", "")],
    "muls": [(A, "        RwUInt32 offset;\n        RwInt32 srcRow;\n"), (B, "            rowBase = tilesPerRow * (y >> 2);\n"), ("                from = (u16 *)(line + offset);\n", "                offset = x * 4;\n                from = (u16 *)(line + offset);\n"), ("                offset += 4;\n", "")],
}
