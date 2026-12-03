"""Wave 52 (R3): fn_804886CC: the length's conversion copy for memcpy (v41/v40) sits between the
two ImageScratch expansions' sizes; the length's type and one inline level deeper on either call."""
SCORE = ["fn_804886CC"]
S0 = "            buffer = ImageScratch(length + (RWSTRLEN(name) + extraSize));\n"
A0 = "        char *buffer = ImageScratch(RWSTRLEN(name) + extraSize);\n"
SIG = "const char *fn_804886CC(const char *name, s32 extraSize,"
WR1 = "static inline char *ImageScratchFirst(s32 size) {\n    return ImageScratch(size);\n}\n\n"
LDL = "            s32 length;\n"
MC = "            memcpy(buffer, path, length);\n"
DEEP = {"w": [],
        "a1": [(SIG, WR1 + SIG), (A0, A0.replace("ImageScratch(", "ImageScratchFirst("))],
        "l1": [(SIG, WR1 + SIG), (S0, S0.replace("ImageScratch(", "ImageScratchFirst("))]}
TY = {"s32": [], "u32": [(LDL, "            u32 length;\n")], "ul": [(LDL, "            unsigned long length;\n")],
      "i": [(LDL, "            int length;\n")], "cast": [(MC, "            memcpy(buffer, path, (unsigned long)length);\n")]}
REPL = {}
for dk, dv in DEEP.items():
    for tk, tv in TY.items():
        REPL[dk + "_" + tk] = dv + tv
