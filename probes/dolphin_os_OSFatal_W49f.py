"""Wave 49 (agent s1), round 6: colsim (GC/1.2.5n) puts the clear loop's 24 * (i / 8) induction
value among the last unrolled temporaries (index ~143) and the line pointer ahead of the other
locals: forms of 24 * (i / 8) that might not be strength-reduced before unrolling, crossed with
the pointer declared last."""
SCORE = ["ScreenReport"]
J = "            j = 24 * (i / 8) + (i % 8);\n"
DECL = "    u32 i;\n    s32 xpos;\n    u8 *ptr;\n    u32 j;\n    u32 k;\n    u32 texel;\n    s32 width;\n    u32 n;\n"
ALTS = {
    "j": (J, [
        "            j = ((i / 8) << 4) + ((i / 8) << 3) + (i % 8);\n",
        "            j = (i / 8) * 16 + (i / 8) * 8 + (i % 8);\n",
        "            j = 24 * (i / 8) + i - 8 * (i / 8);\n",
        "            j = 24 * (i / 8) + (i - (i / 8) * 8);\n",
        "            j = 24 * (i >> 3) + i % 8;\n",
        "            j = 3 * (i / 8 * 8) + (i % 8);\n",
        "            j = (i / 8 * 8) * 3 + (i % 8);\n",
        "            j = i + 2 * (i / 8 * 8);\n",
    ]),
    "decl": (DECL, [
        "    u32 i;\n    s32 xpos;\n    u32 j;\n    u32 k;\n    u32 texel;\n    s32 width;\n    u32 n;\n    u8 *ptr;\n",
    ]),
}
ALTS_MODE = "cross"
