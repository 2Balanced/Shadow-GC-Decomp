"""Wave 53 (R3): fn_80488088 (RwImageApplyMask): the palette case's cursor as a declared local
numbered below its column counter (colsim: the strength-reduced cursor v193 must be coloured after
the counter and the mask stride)."""
SCORE = ["fn_80488088"]
A = """                const u8 *src = maskRow;
                s32 x;

                for (x = 0; x < image->width; x++) {
                    dst[3] = maskPalette[src[x]].alpha;
                    dst += 4;
                }
"""
REPL = {}
DECLS = {
    "sx": "                const u8 *src = maskRow;\n                s32 x;\n\n",
    "xs": "                s32 x;\n                const u8 *src = maskRow;\n\n",
    "xs2": "                s32 x;\n                const u8 *src;\n\n                src = maskRow;\n",
}
BOD = {
    "idx0": "                    dst[3] = maskPalette[src[0]].alpha;\n                    src++;\n                    dst += 4;\n",
    "deref": "                    dst[3] = maskPalette[*src].alpha;\n                    src++;\n                    dst += 4;\n",
    "idx0b": "                    dst[3] = maskPalette[src[0]].alpha;\n                    dst += 4;\n                    src++;\n",
    "src1": "                    dst[3] = maskPalette[src[0]].alpha;\n                    src += 1;\n                    dst += 4;\n",
    "xidx": "                    dst[3] = maskPalette[src[x]].alpha;\n                    dst += 4;\n",
}
for dk, d in DECLS.items():
    for bk, b in BOD.items():
        REPL[dk + "_" + bk] = [(A, d + "                for (x = 0; x < image->width; x++) {\n" + b + "                }\n")]

# round 2: the mask stride not a declared local (a hoisted load is a late temporary, coloured first)
S1 = "        s32 maskStride;\n"
S2 = "        maskStride = mask->stride;\n"
S3 = "            maskRow += maskStride;\n"
R2 = {}
for k, v in list(REPL.items()):
    if k.endswith("_idx0") or k.endswith("_xidx"):
        R2["ns_" + k] = v + [(S1, ""), (S2, ""), (S3, "            maskRow += mask->stride;\n")]
REPL = R2

# round 3 (autowant greedy on ns_xs_idx0): the palette case's counter declared between y and
# maskRow, the 32-bit case's counter declared ahead of its cursor
base = R2["ns_xs_idx0"]
C32 = """            case 32: {
                const u8 *src = maskRow;
                s32 x;
"""
C32b = """            case 32: {
                s32 x;
                const u8 *src = maskRow;
"""
YD = "        s32 maskDepth;\n        s32 y;\n"
REPL = {
    "r3a": [(A, DECLS["xs"].replace("                s32 x;\n", "") + "                for (x = 0; x < image->width; x++) {\n" + BOD["idx0"] + "                }\n"),
            (S1, ""), (S2, ""), (S3, "            maskRow += mask->stride;\n"), (YD, YD + "        s32 x;\n"), (C32, C32b)],
    "r3b": [(A, DECLS["xs"].replace("                s32 x;\n", "") + "                for (x = 0; x < image->width; x++) {\n" + BOD["idx0"] + "                }\n"),
            (S1, ""), (S2, ""), (S3, "            maskRow += mask->stride;\n"), (YD, YD + "        s32 x;\n")],
    "r3c": base + [(C32, C32b)],
}
