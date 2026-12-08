"""Wave 59 (C3): fn_803C4ADC structural variants on v2 (history pointers saved and restored at
the block end, the table through a declared pointer, climbed declarations: 30 rows): where the
restore stands, the order of the history loads and of nblk, the hL/hR copies as statements, and
the 4th prediction's products (colsim: the k1 product created first gives retail's r21/r26)."""
import os, re, itertools
SCORE = ["fn_803C4ADC"]
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEAD = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
def fn(path):
    t = open(path, encoding="utf-8").read().replace("\r\n", "\n")
    a = t.index(HEAD)
    return t[a:t.index("\n}\n", a) + 3]
ROFN = fn(os.path.join(_root, "src", "CRI", "adx_adpcm.c"))
OFN = fn(os.path.join(_root, "build", "t", os.environ.get("W59BASE", "v2") + ".c"))
REPL = {"base": [(ROFN, OFN)]}
RST = "        src += 0x12;\n        histL = hL;\n        histR = hR;\n    }\n"
INNER_END = "            dstR += 2;\n        }\n"
LOADS = ["    s1L = histL[0];\n", "    s2L = histL[1];\n", "    s1R = histR[0];\n", "    s2R = histR[1];\n"]
NB = "    nblk = nsmpl / 2;\n"
def var(f, **o):
    if o.get("rst") == "before_src":
        f = f.replace(RST, "        histL = hL;\n        histR = hR;\n        src += 0x12;\n    }\n")
    elif o.get("rst") == "rl":
        f = f.replace(RST, "        src += 0x12;\n        histR = hR;\n        histL = hL;\n    }\n")
    elif o.get("rst") == "inner_end":
        f = f.replace(RST, "        src += 0x12;\n    }\n").replace(INNER_END, "            dstR += 2;\n            histL = hL;\n            histR = hR;\n        }\n")
    if "loads" in o:
        blk = "".join(LOADS)
        f = f.replace(blk, "".join(LOADS[i] for i in o["loads"]))
    if o.get("nb") == "after":
        blk = "".join(LOADS) if "loads" not in o else "".join(LOADS[i] for i in o["loads"])
        f = f.replace(NB + blk, blk + NB)
    if o.get("hcopy"):
        f = f.replace("    s16 *hL = histL;\n", "    s16 *hL;\n").replace("    s16 *hR = histR;\n", "    s16 *hR;\n")
        where = o["hcopy"]
        cp = "    hL = histL;\n    hR = histR;\n"
        if where == "top":
            f = f.replace(NB, cp + NB, 1)
        elif where == "afterloads":
            f = f.replace("    for (i = 0; i < nblk; i++) {\n", cp + "    for (i = 0; i < nblk; i++) {\n", 1)
    if o.get("p3"):
        f = f.replace("k0 * v1R + k1 * s1R", "k1 * s1R + k0 * v1R")
    if o.get("pall"):
        for a, b in [("k0 * s1L + k1 * s2L", "k1 * s2L + k0 * s1L"), ("k0 * s1R + k1 * s2R", "k1 * s2R + k0 * s1R"),
                     ("k0 * s2L + k1 * s1L", "k1 * s1L + k0 * s2L"), ("k0 * v1R + k1 * s1R", "k1 * s1R + k0 * v1R")]:
            f = f.replace(a, b)
    return f
opts = {
    "rst": [None, "before_src", "rl", "inner_end"],
    "loads": [None, (1, 0, 3, 2), (2, 3, 0, 1), (1, 0, 2, 3), (0, 1, 3, 2)],
    "nb": [None, "after"],
    "hcopy": [None, "top", "afterloads"],
    "p3": [None, 1],
}
for combo in itertools.product(*opts.values()):
    o = {k: v for k, v in zip(opts.keys(), combo) if v is not None}
    nz = sum(1 for v in combo if v is not None)
    if nz > 2:
        continue
    name = "_".join("%s%s" % (k, "".join(map(str, v)) if isinstance(v, tuple) else v) for k, v in o.items()) or "same"
    if name == "same":
        continue
    REPL[name] = [(ROFN, var(OFN, **o))]
