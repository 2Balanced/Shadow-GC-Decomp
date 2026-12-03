"""Wave 52 (R3): fn_804886CC with ImageScratch writing its parameter (W52R3 'w', 8 rows): the
sum's spellings and declaration orders, with and without copy propagation."""
import itertools
SCORE = ["fn_804886CC"]
LD = "            char *next;\n            s32 length;\n            char *buffer;\n"
S0 = "            buffer = ImageScratch(length + (RWSTRLEN(name) + extraSize));\n"
A0 = "        char *buffer = ImageScratch(RWSTRLEN(name) + extraSize);\n"
SIG = "const char *fn_804886CC(const char *name, s32 extraSize,"
W = "static inline char *ImageScratch(s32 size) {\n    if (size"
PO = "#pragma opt_propagation off\n"
D = {"n": "            char *next;\n", "l": "            s32 length;\n", "b": "            char *buffer;\n", "s": "            s32 size;\n"}
WR = {"c": "    size = (s32)size;\n", "a": "    size = size + 0;\n", "s": "    size = size;\n"}
FORMS = {
 "s1": "            size = RWSTRLEN(name) + extraSize;\n            buffer = ImageScratch(length + size);\n",
 "s4": "            size = RWSTRLEN(name) + extraSize;\n            size = length + size;\n            buffer = ImageScratch(size);\n",
 "s0": None,
}
AF = {"a0": None, "a1": "        s32 size = RWSTRLEN(name) + extraSize;\n        char *buffer = ImageScratch(size);\n"}
REPL = {}
for wk, wv in WR.items():
    for fk, fv in FORMS.items():
        perms = itertools.permutations("nlbs") if fv else [tuple("nlb")]
        for perm in perms:
            for ak, av in AF.items():
                for po in (0, 1):
                    r = [(W, W.replace("{\n", "{\n" + wv, 1))]
                    if fv:
                        r += [(LD, "".join(D[c] for c in perm)), (S0, fv)]
                    if av:
                        r.append((A0, av))
                    if po:
                        r.append((SIG, PO + SIG))
                    REPL["%s_%s_%s_%s_%d" % (wk, fk, "".join(perm), ak, po)] = r
