"""Wave 56 (C3): fn_803B90A4's SSND gather in a variable of its own (first web: the copy from the
back end's gather is not coalesced, so the gather keeps its late index)."""
SCORE = ["fn_803B90A4"]
SS = "                size = AIFF_RD32(p);\n                size = AIFF_SWAP32(size);\n                p += 4;\n                data = p + size;\n"
D = "    s32 hi; /* the high byte of a 16-bit field */\n"
DECLS = {
    "a": ("    u8 *p;\n", "    u8 *p;\n    %s;\n"),
    "z": (D, D + "    %s;\n"),
    "m": ("    s32 size;\n", "    s32 size;\n    %s;\n"),
    "n": ("    s32 size;\n", "    %s;\n    s32 size;\n"),
}
BODY = {
    "1": "                ofs = AIFF_RD32(p);\n                size = AIFF_SWAP32(ofs);\n                p += 4;\n                data = p + size;\n",
    "2": "                ofs = AIFF_RD32(p);\n                ofs = AIFF_SWAP32(ofs);\n                p += 4;\n                data = p + ofs;\n",
    "3": "                ofs = AIFF_RD32(p);\n                p += 4;\n                data = p + AIFF_SWAP32(ofs);\n",
}
REPL = {}
for dk, (old, new) in DECLS.items():
    for ty in ["s32", "u32"]:
        for bk, body in BODY.items():
            REPL["%s%s_%s" % (dk, bk, ty)] = [(old, new % (ty + " ofs")), (SS, body)]
