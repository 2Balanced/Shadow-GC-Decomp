"""Wave 52 (R3): fn_804886CC - the scratch size as an inline's parameter that the inline writes
(wave 51 M4: a written parameter keeps the argument a variable created first)."""
SCORE = ["fn_804886CC"]
S0 = "            buffer = ImageScratch(length + (RWSTRLEN(name) + extraSize));\n"
A0 = "        char *buffer = ImageScratch(RWSTRLEN(name) + extraSize);\n"
SIG = "const char *fn_804886CC(const char *name, s32 extraSize,"
H1 = "static inline char *ImageScratchFor(s32 size, s32 length) {\n    size = length + size;\n    return ImageScratch(size);\n}\n\n"
H2 = "static inline char *ImageScratchFor(s32 length, s32 size) {\n    size = length + size;\n    return ImageScratch(size);\n}\n\n"
H3 = "static inline char *ImageScratchFor(s32 size, s32 length) {\n    size += length;\n    return ImageScratch(size);\n}\n\n"
H4 = "static inline char *ImageScratchFor(s32 size, s32 length) {\n    return ImageScratch(length + size);\n}\n\n"
H5 = "static inline char *ImageScratchFor(s32 length, const char *name, s32 extraSize) {\n    length += RWSTRLEN(name) + extraSize;\n    return ImageScratch(length);\n}\n\n"
H6 = "static inline char *ImageScratchFor(s32 length, const char *name, s32 extraSize) {\n    length = length + (RWSTRLEN(name) + extraSize);\n    return ImageScratch(length);\n}\n\n"
C1 = "            buffer = ImageScratchFor(RWSTRLEN(name) + extraSize, length);\n"
C2 = "            buffer = ImageScratchFor(length, RWSTRLEN(name) + extraSize);\n"
C5 = "            buffer = ImageScratchFor(length, name, extraSize);\n"
W = "static inline char *ImageScratch(s32 size) {\n    if (size"
W2 = "static inline char *ImageScratch(s32 size) {\n    size = (s32)size;\n    if (size"
PO = "#pragma opt_propagation off\n"
REPL = {"base": []}
for hn, h, c in (("h1", H1, C1), ("h2", H2, C2), ("h3", H3, C1), ("h4", H4, C1), ("h5", H5, C5), ("h6", H6, C5)):
    REPL[hn] = [(SIG, h + SIG), (S0, c)]
    REPL[hn + "w"] = [(SIG, h + SIG), (S0, c), (W, W2)]
    REPL[hn + "p"] = [(SIG, h + PO + SIG), (S0, c)]
REPL["w"] = [(W, W2)]
REPL["wp"] = [(W, W2), (SIG, PO + SIG)]
