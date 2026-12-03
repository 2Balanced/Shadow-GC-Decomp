"""Wave 52 (R3): fn_804886CC after W52R3 'w': the first branch's ImageScratch expansion must be
numbered below the loop's (autowant: v40 -> 38.5); one inline level deeper on either call."""
SCORE = ["fn_804886CC"]
S0 = "            buffer = ImageScratch(length + (RWSTRLEN(name) + extraSize));\n"
A0 = "        char *buffer = ImageScratch(RWSTRLEN(name) + extraSize);\n"
SIG = "const char *fn_804886CC(const char *name, s32 extraSize,"
WR1 = "static inline char *ImageScratchFirst(s32 size) {\n    return ImageScratch(size);\n}\n\n"
WR2 = "static inline char *ImageScratchFirst(s32 size) {\n    char *buffer = ImageScratch(size);\n\n    return buffer;\n}\n\n"
WR3 = "static inline char *ImageScratchFirst(const char *name, s32 extraSize) {\n    return ImageScratch(RWSTRLEN(name) + extraSize);\n}\n\n"
REPL = {
    "a1": [(SIG, WR1 + SIG), (A0, A0.replace("ImageScratch(", "ImageScratchFirst("))],
    "a2": [(SIG, WR2 + SIG), (A0, A0.replace("ImageScratch(", "ImageScratchFirst("))],
    "a3": [(SIG, WR3 + SIG), (A0, "        char *buffer = ImageScratchFirst(name, extraSize);\n")],
    "l1": [(SIG, WR1 + SIG), (S0, S0.replace("ImageScratch(", "ImageScratchFirst("))],
    "l2": [(SIG, WR2 + SIG), (S0, S0.replace("ImageScratch(", "ImageScratchFirst("))],
}
