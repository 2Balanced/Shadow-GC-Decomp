"""Wave 52 (R3): fn_804886CC, ImageScratch writing its parameter plus the name size as an inline
result (wave 47: that keeps length + (strlen + extra))."""
import itertools
SCORE = ["fn_804886CC"]
LD = "            char *next;\n            s32 length;\n            char *buffer;\n"
S0 = "            buffer = ImageScratch(length + (RWSTRLEN(name) + extraSize));\n"
A0 = "        char *buffer = ImageScratch(RWSTRLEN(name) + extraSize);\n"
SIG = "const char *fn_804886CC(const char *name, s32 extraSize,"
W = "static inline char *ImageScratch(s32 size) {\n    if (size"
D = {"n": "            char *next;\n", "l": "            s32 length;\n", "b": "            char *buffer;\n"}
WR = {"c": "    size = (s32)size;\n", "none": ""}
NS = {"ns": "static inline s32 ImageNameSize(const char *name, s32 extraSize) {\n    return RWSTRLEN(name) + extraSize;\n}\n\n",
      "nw": "static inline s32 ImageNameSize(const char *name, s32 extraSize) {\n    extraSize = RWSTRLEN(name) + extraSize;\n    return extraSize;\n}\n\n",
      "nx": "static inline s32 ImageNameSize(const char *name, s32 extraSize) {\n    extraSize += RWSTRLEN(name);\n    return extraSize;\n}\n\n"}
S3 = "            buffer = ImageScratch(length + ImageNameSize(name, extraSize));\n"
A3 = "        char *buffer = ImageScratch(ImageNameSize(name, extraSize));\n"
REPL = {}
for wk, wv in WR.items():
    for nk, nv in NS.items():
        for perm in itertools.permutations("nlb"):
            for a in (0, 1):
                r = [(W, W.replace("{\n", "{\n" + wv, 1)), (SIG, nv + SIG), (LD, "".join(D[c] for c in perm)), (S0, S3)]
                if a:
                    r.append((A0, A3))
                REPL["%s_%s_%s_%d" % (wk, nk, "".join(perm), a)] = r
