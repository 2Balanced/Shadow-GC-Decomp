"""Wave 52 (R3): fn_804886CC at 2 rows: flat spellings of the loop's sum (retail adds
strlen + extra first, then length + that)."""
SCORE = ["fn_804886CC"]
S0 = "            buffer = ImagePathScratch(length + (RWSTRLEN(name) + extraSize));\n"
REPL = {"base": []}
for i, e in enumerate(["length + RWSTRLEN(name) + extraSize", "RWSTRLEN(name) + length + extraSize",
                       "extraSize + length + RWSTRLEN(name)", "RWSTRLEN(name) + extraSize + length",
                       "extraSize + RWSTRLEN(name) + length", "length + extraSize + RWSTRLEN(name)",
                       "extraSize + (length + RWSTRLEN(name))", "extraSize + (RWSTRLEN(name) + length)",
                       "RWSTRLEN(name) + (extraSize + length)", "RWSTRLEN(name) + (length + extraSize)"]):
    REPL["e%d" % i] = [(S0, "            buffer = ImagePathScratch(%s);\n" % e)]
# simplify: e0 with the plain ImageScratch, and the first branch as it was
E0 = "            buffer = ImagePathScratch(length + RWSTRLEN(name) + extraSize);\n"
FB = "        char *buffer;\n\n        size = RWSTRLEN(name) + extraSize;\n        buffer = ImageScratch(size);\n"
FB0 = "        char *buffer = ImageScratch(RWSTRLEN(name) + extraSize);\n"
SD = "    s32 size;\n    char *path = IMAGEGLOBAL(imagePath);\n"
SD0 = "    char *path = IMAGEGLOBAL(imagePath);\n"
REPL = {
    "e0": [(S0, E0)],
    "plain": [(S0, E0.replace("ImagePathScratch", "ImageScratch"))],
    "plain_fb0": [(S0, E0.replace("ImagePathScratch", "ImageScratch")), (FB, FB0), (SD, SD0)],
    "w_fb0": [(S0, E0), (FB, FB0), (SD, SD0)],
}
