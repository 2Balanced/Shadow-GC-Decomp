"""Wave 52 (R3): fn_804886CC: the first branch's size numbered below the loop's (autowant: 38.5,
between `path` and the loop's ImageScratch parameter): the size as a function local declared
before or after `path`, the param-writing ImageScratch on one or both calls."""
import os
SCORE = ["fn_804886CC"]
S0 = "            buffer = ImageScratch(length + (RWSTRLEN(name) + extraSize));\n"
A0 = "        char *buffer = ImageScratch(RWSTRLEN(name) + extraSize);\n"
SIG = "const char *fn_804886CC(const char *name, s32 extraSize,"
PD = "    char *path = IMAGEGLOBAL(imagePath);\n"
WFN = "static inline char *ImageScratch(s32 size) {\n    size = (s32)size;\n"
_here = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else "probes"
_src = open(os.path.join(_here, "..", "src", "RenderWare", "RwImage.c")).read().replace("\r\n", "\n")
_i = _src.index(WFN)
_j = _src.index("\n}\n", _i) + 3
PLAIN = _src[_i:_j].replace(WFN, "static inline char *ImageScratchPlain(s32 size) {\n") + "\n"
REPL = {}
FIRST = {
    "f0": "        char *buffer;\n\n        size = RWSTRLEN(name) + extraSize;\n        buffer = %s(size);\n",
    "f1": "        char *buffer = %s(size = RWSTRLEN(name) + extraSize);\n",
    "f2": "        char *buffer;\n\n        size = RWSTRLEN(name);\n        size += extraSize;\n        buffer = %s(size);\n",
    "f3": "        char *buffer = %s(RWSTRLEN(name) + extraSize);\n",
}
DECL = {
    "before": [(PD, "    s32 size;\n" + PD)],
    "after": [(PD, PD + "    s32 size;\n")],
    "none": [],
}
for fk, fv in FIRST.items():
    for dk, dv in DECL.items():
        if (dk == "none") != (fk == "f3"):
            continue
        for mode in ("both", "plainfirst"):
            r = list(dv)
            if mode == "both":
                r.append((A0, fv % "ImageScratch"))
            else:
                r.append((A0, fv % "ImageScratchPlain"))
                r.append(("/* RwImageSetPath. */", PLAIN + "/* RwImageSetPath. */"))
            REPL["%s_%s_%s" % (fk, dk, mode)] = r

# second round: f0_before_plainfirst (2 rows) plus the loop's sum spellings (retail adds
# length + (strlen + extra); GC/2.7 gives (strlen + length) + extra)
BASE = REPL["f0_before_plainfirst"]
NS = "static inline s32 ImageNameSize(const char *name, s32 extraSize) {\n    return RWSTRLEN(name) + extraSize;\n}\n\n"
LOOPS = {
    "L1": [(S0, "            buffer = ImageScratch(length + ImageNameSize(name, extraSize));\n"), (SIG, NS + SIG)],
    "L2": [(S0, "            size = RWSTRLEN(name) + extraSize;\n            buffer = ImageScratch(length + size);\n")],
    "L3": [(S0, "            size = RWSTRLEN(name) + extraSize;\n            size = length + size;\n            buffer = ImageScratch(size);\n")],
    "L5": [(S0, "            size = RWSTRLEN(name) + extraSize;\n            buffer = ImageScratchPlain(length + size);\n")],
    "L6": [(S0, "            size = RWSTRLEN(name) + extraSize;\n            size = length + size;\n            buffer = ImageScratchPlain(size);\n")],
    "L7": [(S0, "            buffer = ImageScratch(length + (s32)(RWSTRLEN(name) + extraSize));\n")],
}
PO = "#pragma opt_propagation off\n"
REPL2 = {}
for lk, lv in LOOPS.items():
    REPL2["r2_" + lk] = BASE + lv
    REPL2["r2_" + lk + "_po"] = BASE + lv + [("#pragma auto_inline off\n/* Calls the callback", "#pragma auto_inline off\n" + PO + "/* Calls the callback")]
REPL2["r2_L0"] = BASE
REPL = REPL2

# third round: keep BASE's numbering, move the association into an inline's written parameter
REPL3 = {"r3_L0": BASE}
HS = {
    "h1": ("static inline char *ImageScratchSum(s32 size, s32 length) {\n    size = length + size;\n    return %s(size);\n}\n\n",
           "            buffer = ImageScratchSum(RWSTRLEN(name) + extraSize, length);\n"),
    "h2": ("static inline char *ImageScratchSum(s32 length, s32 size) {\n    size = length + size;\n    return %s(size);\n}\n\n",
           "            buffer = ImageScratchSum(length, RWSTRLEN(name) + extraSize);\n"),
    "h3": ("static inline char *ImageScratchSum(s32 length, s32 size) {\n    length = length + size;\n    return %s(length);\n}\n\n",
           "            buffer = ImageScratchSum(length, RWSTRLEN(name) + extraSize);\n"),
    "h4": ("static inline char *ImageScratchSum(s32 size, s32 length) {\n    return %s(length + size);\n}\n\n",
           "            buffer = ImageScratchSum(RWSTRLEN(name) + extraSize, length);\n"),
    "h5": ("static inline char *ImageScratchSum(s32 length, s32 size) {\n    return %s(length + size);\n}\n\n",
           "            buffer = ImageScratchSum(length, RWSTRLEN(name) + extraSize);\n"),
}
for hk, (hd, call) in HS.items():
    for inner in ("ImageScratch", "ImageScratchPlain"):
        REPL3["r3_%s_%s" % (hk, inner[-5:])] = BASE + [("/* Calls the callback", (hd % inner) + "/* Calls the callback"), (S0, call)]
REPL = REPL3

# fourth round: h1/h2/h3 under scoped optimizer pragmas (the copy of the argument kept)
REPL4 = {}
PR = {"po": "#pragma opt_propagation off\n", "cs": "#pragma opt_common_subs off\n", "da": "#pragma opt_dead_assignments off\n",
      "lt": "#pragma opt_lifetimes off\n", "pocs": "#pragma opt_propagation off\n#pragma opt_common_subs off\n"}
for hk in ("h1", "h2", "h3"):
    hd, call = HS[hk]
    for inner in ("ImageScratch", "ImageScratchPlain"):
        for pk, pv in PR.items():
            REPL4["r4_%s_%s_%s" % (hk, inner[-5:], pk)] = BASE + [("/* Calls the callback", (hd % inner) + "/* Calls the callback"), (S0, call), (SIG, pv + SIG)]
REPL = REPL4

# fifth round: one node for both steps (opt_lifetimes off: a variable is one node over all its
# definitions), the loop's sum in the function-scope size or a loop local
REPL5 = {"r5_L0": BASE}
LD = "            char *next;\n            s32 length;\n            char *buffer;\n"
LS = {
    "f3": "            size = RWSTRLEN(name) + extraSize;\n            size = length + size;\n            buffer = ImageScratch(size);\n",
    "f3p": "            size = RWSTRLEN(name) + extraSize;\n            size = length + size;\n            buffer = ImageScratchPlain(size);\n",
    "f2": "            size = RWSTRLEN(name) + extraSize;\n            buffer = ImageScratch(length + size);\n",
    "f2p": "            size = RWSTRLEN(name) + extraSize;\n            buffer = ImageScratchPlain(length + size);\n",
    "f6": "            size = RWSTRLEN(name) + extraSize;\n            size += length;\n            buffer = ImageScratchPlain(size);\n",
}
for lk, lv in LS.items():
    for pk in ("lt", "none", "ltpo"):
        pv = {"lt": "#pragma opt_lifetimes off\n", "none": "", "ltpo": "#pragma opt_lifetimes off\n#pragma opt_propagation off\n"}[pk]
        for dk in ("fn", "loop"):
            r = BASE + [(S0, lv), (SIG, pv + SIG)]
            if dk == "loop":
                for perm in ("nlbs", "snlb", "nslb", "nlsb"):
                    D = {"n": "            char *next;\n", "l": "            s32 length;\n", "b": "            char *buffer;\n", "s": "            s32 size;\n"}
                    REPL5["r5_%s_%s_%s_%s" % (lk, pk, dk, perm)] = r + [(LD, "".join(D[c] for c in perm))]
            else:
                REPL5["r5_%s_%s_%s" % (lk, pk, dk)] = r
REPL = REPL5

# sixth round: a loop-local size (one register for both steps), all declaration orders, sum
# spellings; first branch as BASE (function-scope size before path) or its own block local
import itertools
REPL6 = {}
A0b = "        char *buffer;\n\n        size = RWSTRLEN(name) + extraSize;\n        buffer = ImageScratchPlain(size);\n"
LS6 = {
    "a": "            size = RWSTRLEN(name) + extraSize;\n            size = length + size;\n            buffer = %s(size);\n",
    "b": "            size = extraSize + RWSTRLEN(name);\n            size = length + size;\n            buffer = %s(size);\n",
    "c": "            size = RWSTRLEN(name) + extraSize;\n            buffer = %s(length + size);\n",
    "d": "            size = RWSTRLEN(name);\n            size += extraSize;\n            size = length + size;\n            buffer = %s(size);\n",
}
D6 = {"n": "            char *next;\n", "l": "            s32 length;\n", "b": "            char *buffer;\n", "s": "            s32 size;\n"}
for lk, lv in LS6.items():
    for fn in ("ImageScratch", "ImageScratchPlain"):
        for perm in itertools.permutations("nlbs"):
            REPL6["r6_%s_%s_%s" % (lk, fn[-5:], "".join(perm))] = BASE + [(S0, lv % fn), (LD, "".join(D6[c] for c in perm))]
REPL = dict(REPL6)
REPL["r2_L1"] = REPL2["r2_L1"]

# seventh round: the loop's scratch call as a copy of ImageScratch that adds the length to its
# written parameter first (one variable for both steps), with and without opt_lifetimes off
REPL7 = {"r7_L0": BASE}
ADDFN = {
    "p1": (PLAIN.replace("ImageScratchPlain(s32 size) {\n", "ImageScratchAdd(s32 size, s32 length) {\n    size = length + size;\n"),
           "            buffer = ImageScratchAdd(RWSTRLEN(name) + extraSize, length);\n"),
    "p2": (PLAIN.replace("ImageScratchPlain(s32 size) {\n", "ImageScratchAdd(s32 length, s32 size) {\n    size = length + size;\n"),
           "            buffer = ImageScratchAdd(length, RWSTRLEN(name) + extraSize);\n"),
    "p3": (PLAIN.replace("ImageScratchPlain(s32 size) {\n", "ImageScratchAdd(s32 size, s32 length) {\n    size += length;\n"),
           "            buffer = ImageScratchAdd(RWSTRLEN(name) + extraSize, length);\n"),
}
for ak, (fd, call) in ADDFN.items():
    for pk, pv in (("none", ""), ("lt", "#pragma opt_lifetimes off\n"), ("po", "#pragma opt_propagation off\n"), ("ltpo", "#pragma opt_lifetimes off\n#pragma opt_propagation off\n")):
        REPL7["r7_%s_%s" % (ak, pk)] = BASE + [("/* RwImageSetPath. */", fd + "/* RwImageSetPath. */"), (S0, call), (SIG, pv + SIG)]
REPL = REPL7

# eighth round: the argument expression's spellings on BASE
REPL8 = {"r8_L0": BASE}
for i, e in enumerate(["(RWSTRLEN(name) + extraSize) + length", "length + (extraSize + RWSTRLEN(name))",
                       "(extraSize + RWSTRLEN(name)) + length", "length + (RWSTRLEN(name) + (s32)extraSize)",
                       "(s32)length + (RWSTRLEN(name) + extraSize)", "length + (RWSTRLEN(name) + extraSize + 0)",
                       "length - -(RWSTRLEN(name) + extraSize)", "length + (s32)(extraSize + RWSTRLEN(name))"]):
    REPL8["r8_e%d" % i] = BASE + [(S0, "            buffer = ImageScratch(%s);\n" % e)]
REPL = REPL8
