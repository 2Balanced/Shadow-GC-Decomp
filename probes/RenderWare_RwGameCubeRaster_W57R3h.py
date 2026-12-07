"""Wave 57 (R3): fn_8049572C with the 32-bit row's derived counter of `tile` (+1 @N from tile's later
web): a loop written as `while` (one label fewer than `for`, build/t/cnt2.py) gives the @N back."""
SCORE = ["fn_8049572C"]
A = "            offset = 0;\n"
INC = "                offset += 4;\n"
FROM = "                from = (u16 *)(line + offset);\n"
RLN = "            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n            tileOffset = 0;\n"
RNL = "            line = src + srcRow;\n            lineOffset = (y & 3) << 2;\n            tileOffset = 0;\n"
T = [(A, "            tile = 0;\n"), (FROM, "                from = (u16 *)(line + (RwUInt32)tile * 4);\n"),
     (INC, "                tile++;\n"), (RLN, RNL)]
L8 = """            for (; x < width; x += 8) {
                memcpy(&dst[((rowBase + tile) << 5) + lineOffset], line + x, 8);
                tile++;
            }
"""
W8 = """            while (x < width) {
                memcpy(&dst[((rowBase + tile) << 5) + lineOffset], line + x, 8);
                tile++;
                x += 8;
            }
"""
L16 = """            for (; x < width; x += 4) {
                memcpy(dst + ((((rowBase + tile) << 4) + lineOffset) << 1), line, 8);
                line += 8;
                tile++;
            }
"""
W16 = """            while (x < width) {
                memcpy(dst + ((((rowBase + tile) << 4) + lineOffset) << 1), line, 8);
                line += 8;
                tile++;
                x += 4;
            }
"""
L32 = "            for (x = 0; x < width; x++) {\n                if ((x & 3) == 0) tileOffset"
W32 = "            x = 0;\n            while (x < width) {\n                if ((x & 3) == 0) tileOffset"
I32 = "                tile++;\n            }\n            srcRow += stride;\n"
REPL = {
    "t": T,
    "t_w8": T + [(L8, W8)],
    "t_w16": T + [(L16, W16)],
    "t_w32": T + [(L32, W32), (I32, "                tile++;\n                x++;\n            }\n            srcRow += stride;\n")],
}
