"""Wave 51 (R3): fn_804886CC: the scratch size as a declared local (numbered with the loop's
locals, so the segment length can be coloured ahead of it), over the loop's declaration orders."""
import itertools
SCORE = ["fn_804886CC"]
LD = "            char *next;\n            s32 length;\n            char *buffer;\n"
S0 = "            buffer = ImageScratch(length + (RWSTRLEN(name) + extraSize));\n"
S1 = "            size = length + (RWSTRLEN(name) + extraSize);\n            buffer = ImageScratch(size);\n"
A0 = "        char *buffer = ImageScratch(RWSTRLEN(name) + extraSize);\n"
A1 = "        s32 size = RWSTRLEN(name) + extraSize;\n        char *buffer = ImageScratch(size);\n"
D = {"n": "            char *next;\n", "l": "            s32 length;\n", "b": "            char *buffer;\n", "s": "            s32 size;\n"}
REPL = {"base": []}
for perm in itertools.permutations("nlbs"):
    for ab in (0, 1):
        r = [(LD, "".join(D[c] for c in perm)), (S0, S1)]
        if ab:
            r.append((A0, A1))
        REPL["%s_%d" % ("".join(perm), ab)] = r
SIG = "const char *fn_804886CC(const char *name, s32 extraSize,"
NS = "static inline s32 ImageNameSize(const char *name, s32 extraSize) {\n    return RWSTRLEN(name) + extraSize;\n}\n\n"
S2 = "            size = length + ImageNameSize(name, extraSize);\n            buffer = ImageScratch(size);\n"
A2 = "        s32 size = ImageNameSize(name, extraSize);\n        char *buffer = ImageScratch(size);\n"
A3 = "        char *buffer = ImageScratch(ImageNameSize(name, extraSize));\n"
S3 = "            buffer = ImageScratch(length + ImageNameSize(name, extraSize));\n"
PD = "    char *path = IMAGEGLOBAL(imagePath);\n"
for perm in itertools.permutations("nlbs"):
    for ab in (0, 1, 2, 3):
        r = [(SIG, NS + SIG), (LD, "".join(D[c] for c in perm)), (S0, S2)]
        if ab == 1:
            r.append((A0, A1))
        elif ab == 2:
            r.append((A0, A2))
        elif ab == 3:
            r.append((A0, A3))
        REPL["ns_%s_%d" % ("".join(perm), ab)] = r
for perm in itertools.permutations("nlb"):
    for ab in (0, 3):
        r = [(SIG, NS + SIG), (LD, "".join(D[c] for c in perm)), (S0, S3)]
        if ab == 3:
            r.append((A0, A3))
        REPL["nt_%s_%d" % ("".join(perm), ab)] = r
S4 = "            size = RWSTRLEN(name) + extraSize;\n            size = length + size;\n            buffer = ImageScratch(size);\n"
S5 = "            size = RWSTRLEN(name) + extraSize;\n            buffer = ImageScratch(length + size);\n"
S6 = "            size = RWSTRLEN(name) + extraSize;\n            size += length;\n            buffer = ImageScratch(size);\n"
for perm in itertools.permutations("nlbs"):
    for ab in (0, 1):
        for sn, ss in (("s4", S4), ("s5", S5), ("s6", S6)):
            r = [(LD, "".join(D[c] for c in perm)), (S0, ss)]
            if ab:
                r.append((A0, A1))
            REPL["%s_%s_%d" % (sn, "".join(perm), ab)] = r
G2 = {}
for k, v in list(REPL.items()):
    if k == "base":
        continue
    nv = []
    for o, n in v:
        if o in (S0,):
            n = n.replace("RWSTRLEN(name) + extraSize", "extraSize + RWSTRLEN(name)")
        nv.append((o, n))
    if k.startswith("ns_"):
        nv = [(o, n.replace("return RWSTRLEN(name) + extraSize;", "return extraSize + RWSTRLEN(name);")) for o, n in nv]
    G2["x" + k] = nv
REPL.update(G2)
FORMS = {
 "f1": "            size = RWSTRLEN(name);\n            size += extraSize;\n            buffer = ImageScratch(length + size);\n",
 "f2": "            size = RWSTRLEN(name);\n            size += extraSize;\n            size = length + size;\n            buffer = ImageScratch(size);\n",
 "f3": "            size = extraSize;\n            size += RWSTRLEN(name);\n            buffer = ImageScratch(length + size);\n",
 "f4": "            size = RWSTRLEN(name);\n            buffer = ImageScratch(length + (size + extraSize));\n",
 "f5": "            size = RWSTRLEN(name) + extraSize;\n            size += length;\n            buffer = ImageScratch(size);\n",
 "f6": "            size = length;\n            size += RWSTRLEN(name) + extraSize;\n            buffer = ImageScratch(size);\n",
}
for fk, fv in FORMS.items():
    for perm in itertools.permutations("nlbs"):
        for ab in (0, 1):
            r = [(LD, "".join(D[c] for c in perm)), (S0, fv)]
            if ab:
                r.append((A0, A1))
            REPL["%s_%s_%d" % (fk, "".join(perm), ab)] = r
SEG = "static inline s32 ImagePathSegment(const char *path, const char *next) {\n    return next - path;\n}\n\n"
L1 = "                length = next - path;\n"
L1n = "                length = ImagePathSegment(path, next);\n"
G3 = {}
for perm in itertools.permutations("nlb"):
    G3["seg_%s" % "".join(perm)] = [(SIG, SEG + SIG), (LD, "".join(D[c] for c in perm)), (L1, L1n)]
    for perm2 in itertools.permutations("nlbs"):
        pass
for perm in itertools.permutations("nlbs"):
    G3["segs_%s" % "".join(perm)] = [(SIG, SEG + SIG), (LD, "".join(D[c] for c in perm)), (L1, L1n), (S0, S1)]
REPL = G3
