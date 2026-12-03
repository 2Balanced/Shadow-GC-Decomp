"""Wave 51 (R3): fn_80488088: colsim wants the palette case's column counter numbered above the
mask stride: the counter declared in the outer case block, in each position."""
SCORE = ["fn_80488088"]
DL = ["        s32 maskDepth;\n", "        s32 y;\n", "        s32 maskStride;\n", "        const u8 *maskRow;\n",
      "        const RwRGBA *maskPalette;\n", "        u8 *imageRow;\n"]
OLD = "".join(DL)
X8 = "                const u8 *src = maskRow;\n                s32 x;\n\n                for (x = 0; x < image->width; x++) {\n                    dst[3] = maskPalette[src[x]].alpha;\n"
X8n = "                const u8 *src = maskRow;\n\n                for (x = 0; x < image->width; x++) {\n                    dst[3] = maskPalette[src[x]].alpha;\n"
X32 = "                const u8 *src = maskRow;\n                s32 x;\n\n                for (x = 0; x < image->width; x++) {\n                    dst[3] = src[3];\n"
X32n = "                const u8 *src = maskRow;\n\n                for (x = 0; x < image->width; x++) {\n                    dst[3] = src[3];\n"
S8 = "                const u8 *src = maskRow;\n\n                for (x = 0; x < image->width; x++) {\n                    dst[3] = maskPalette[src[x]].alpha;\n"
REPL = {"base": []}
for pos in range(7):
    d = list(DL)
    d.insert(pos, "        s32 x;\n")
    REPL["x8_%d" % pos] = [(OLD, "".join(d)), (X8, X8n)]
    REPL["xb_%d" % pos] = [(OLD, "".join(d)), (X8, X8n), (X32, X32n)]
    d2 = list(DL)
    d2.insert(pos, "        const u8 *src;\n")
    REPL["s8_%d" % pos] = [(OLD, "".join(d2)), (X8, X8.replace("const u8 *src = maskRow;", "src = maskRow;"))]
    REPL["sb_%d" % pos] = [(OLD, "".join(d2)), (X8, X8.replace("const u8 *src = maskRow;", "src = maskRow;")), (X32, X32.replace("const u8 *src = maskRow;", "src = maskRow;"))]
