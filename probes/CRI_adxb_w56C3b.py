"""Wave 56 (C3): fn_803BA638 declaration orders (retail colours nrest, pos, blk last: r31, r30, r29)."""
import itertools
SCORE = ["fn_803BA638"]
START = "#pragma opt_common_subs off\nvoid fn_803BA638(ADXB adxb) {\n"
END = "#pragma opt_common_subs reset\n"
TYPES = {"pd": "void *", "dst": "s16 *"}
LOADS = {"blk": "adxb->f58", "pos": "adxb->f68", "total": "adxb->f60", "nfree": "adxb->f6c", "f70": "adxb->f70"}
LOADORDER = ["blk", "pos", "total", "nfree", "f70"]
TPART = "    pad = t = blk - 1;\n    t += f70;\n    nfill = t / blk;\n    pad -= t % blk;\n"
NREST = "    nrest = (total - pos - 1 + blk) / blk;\n"
REST = """    n = adxb->f4c / adxb->f50;
    m = nrest * blk;
    if (nfill < nrest && pos + m - pad < total) {
        nrest++;
    }
    if (f70 < nfree) {
        nfree += pad;
    }
    if (n > nfree / blk) {
        n = nfree / blk;
    }
    if (n > nfill) {
        n = nfill;
    }
    if (n > nrest) {
        n = nrest;
    }
    if (adxb->f50 == 2) {
        pd = adxb->adxpd;
        dst = adxb->f5c + adxb->f68;
        fn_803C3DF4(pd, adxb->f48, n * 2, dst, dst + adxb->f64);
        fn_803C3DA0(pd);
    } else if (adxb->fdc != NULL) {
        pd = adxb->adxpd;
        dst = adxb->f5c + adxb->f68;
        fn_803C3DC0(pd, adxb->f48, n, dst, dst + adxb->f64);
        fn_803C3DA0(pd);
    } else {
        pd = adxb->adxpd;
        fn_803C3E28(pd, adxb->f48, n, adxb->f5c + adxb->f68, NULL);
        fn_803C3DA0(pd);
    }
}
"""
BASEDECL = ["blk", "pos", "total", "nfree", "f70", "t", "nfill", "nrest", "pad", "n", "pd", "dst", "m"]

def fn(decl, pre="#pragma opt_common_subs off\n", post="#pragma opt_common_subs reset\n", loadorder=LOADORDER, tpart=TPART, nrest=NREST, rest=REST, extra=""):
    s = pre + "void fn_803BA638(ADXB adxb) {\n"
    for v in decl:
        s += "    %s%s;\n" % (TYPES.get(v, "s32 "), v)
    s += "\n"
    for v in loadorder:
        s += "    %s = %s;\n" % (v, LOADS[v])
    s += extra + tpart + nrest + rest + post
    return s

import re as _re
def _orig():
    import os
    src = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src/CRI/adxb.c"), encoding="utf-8").read()
    a = src.index(START); b = src.index(END, a) + len(END)
    return src[a:b]
ORIG = _orig()
REPL = {"base": []}
REPL["flat"] = [(ORIG, fn(BASEDECL))]
others = [v for v in BASEDECL if v not in ("nrest", "pos", "blk")]
for p in itertools.permutations(["nrest", "pos", "blk"]):
    REPL["L_" + "_".join(p)] = [(ORIG, fn(others + list(p)))]
    REPL["F_" + "_".join(p)] = [(ORIG, fn(list(p) + others))]
NRV = {
 "pre": "    d = total - pos;\n    nrest = (blk + --d) / blk;\n",
 "pre2": "    d = total - pos;\n    nrest = (--d + blk) / blk;\n",
 "nr1": "    nrest = total - pos;\n    nrest = (blk + --nrest) / blk;\n",
 "nr2": "    nrest = total - pos;\n    nrest--;\n    nrest = (blk + nrest) / blk;\n",
 "dd": "    d = total - pos - 1;\n    nrest = (blk + d) / blk;\n",
}
DO = {"a": others + ["blk", "nrest", "pos"], "b": BASEDECL}
for nk, nv in NRV.items():
    for dk, dv in DO.items():
        dl = list(dv) + (["d"] if "d =" in nv else [])
        REPL["N%s_%s" % (nk, dk)] = [(ORIG, fn(dl, nrest=nv))]
        if "d =" in nv:
            for pk, ps in {"P": ["opt_propagation"], "D": ["opt_dead_assignments"], "PD": ["opt_propagation", "opt_dead_assignments"]}.items():
                a = "".join("#pragma %s off\n" % p for p in ps); b = "".join("#pragma %s reset\n" % p for p in ps)
                REPL["N%s_%s_%s" % (nk, dk, pk)] = [(ORIG, fn(dl, pre="#pragma opt_common_subs off\n" + a, post="#pragma opt_common_subs reset\n" + b, nrest=nv))]
NPRE = NRV["pre"]
TPV = {
 "x1": "    t = blk - 1;\n    x = t;\n    t = f70 + t;\n    nfill = t / blk;\n    pad = x - t % blk;\n",
 "x2": "    t = blk - 1;\n    x = t;\n    t += f70;\n    nfill = t / blk;\n    pad = x - t % blk;\n",
 "x3": "    x = t = blk - 1;\n    t = f70 + t;\n    nfill = t / blk;\n    pad = x - t % blk;\n",
}
for tk, tv in TPV.items():
    for dk, dv in {"a": others + ["blk", "nrest", "pos"], "b": BASEDECL}.items():
        for xk in ["xs", "xe"]:
            dl = list(dv) + ["d"]
            dl = (["x"] + dl) if xk == "xs" else (dl + ["x"])
            REPL["T%s_%s_%s" % (tk, dk, xk)] = [(ORIG, fn(dl, nrest=NPRE, tpart=tv))]
LPRE = "#pragma opt_common_subs off\n#pragma opt_lifetimes off\n"
LPOST = "#pragma opt_lifetimes reset\n#pragma opt_common_subs reset\n"
TPV2 = dict(TPV)
TPV2["p0"] = TPART
TPV2["p1"] = "    pad = t = blk - 1;\n    t = f70 + t;\n    nfill = t / blk;\n    pad -= t % blk;\n"
TPV2["p2"] = "    t = blk - 1;\n    t = f70 + t;\n    nfill = t / blk;\n    pad = (blk - 1) - t % blk;\n"
for tk, tv in TPV2.items():
    for dk, dv in {"a": others + ["blk", "nrest", "pos"], "b": BASEDECL}.items():
        for xk in ["xs", "xe"]:
            if "x =" not in tv and xk == "xe":
                continue
            dl = list(dv) + ["d"]
            if "x =" in tv:
                dl = (["x"] + dl) if xk == "xs" else (dl + ["x"])
            REPL["L%s_%s_%s" % (tk, dk, xk)] = [(ORIG, fn(dl, pre=LPRE, post=LPOST, nrest=NPRE, tpart=tv))]
TX1 = TPV["x1"]
CORE = ["x", "t", "total", "f70", "nfill", "nfree", "nrest", "pos", "blk"]
SMALL = ["pad", "n", "m", "pd", "dst", "d"]
for pos_ in range(0, 10):
    dl = CORE[:pos_] + SMALL + CORE[pos_:]
    REPL["H%d" % pos_] = [(ORIG, fn(dl, pre=LPRE, post=LPOST, nrest=NPRE, tpart=TX1))]
    REPL["Hd%d" % pos_] = [(ORIG, fn(dl, pre=LPRE, post=LPOST, nrest=NRV["dd"], tpart=TX1))]
LONLY = "#pragma opt_lifetimes off\n"
LONLYE = "#pragma opt_lifetimes reset\n"
TP2 = TPV2["p2"]
for pos_ in range(0, 10):
    CORE2 = ["t", "total", "f70", "nfill", "nfree", "nrest", "pos", "blk"]
    dl = CORE2[:pos_] + SMALL + CORE2[pos_:]
    REPL["C%d" % pos_] = [(ORIG, fn(dl, pre=LONLY, post=LONLYE, nrest=NPRE, tpart=TP2))]
    REPL["Cd%d" % pos_] = [(ORIG, fn(dl, pre=LONLY, post=LONLYE, nrest=NRV["dd"], tpart=TP2))]
CORE2 = ["t", "total", "f70", "nfill", "nfree", "nrest", "pos", "blk"]
DL5 = CORE2[:5] + SMALL + CORE2[5:]
for p2 in ["opt_propagation", "opt_dead_assignments", "opt_loop_invariants", "opt_strength_reduction", "opt_dead_code"]:
    for p3 in [None, "opt_propagation", "opt_dead_assignments"]:
        if p3 == p2:
            continue
        ps = [p for p in ["opt_lifetimes", p2, p3] if p]
        a = "".join("#pragma %s off\n" % p for p in ps); b = "".join("#pragma %s reset\n" % p for p in ps)
        REPL["Q_%s_%s" % (p2[4:9], (p3 or "-")[4:9])] = [(ORIG, fn(DL5, pre=a, post=b, nrest=NPRE, tpart=TP2))]
LOADS["len"] = "adxb->f4c"
REST_LEN = REST.replace("    n = adxb->f4c / adxb->f50;\n", "    n = len / adxb->f50;\n")
assert REST_LEN != REST
CORE3 = ["len", "t", "total", "f70", "nfill", "nfree", "nrest", "pos", "blk"]
for lo_k, lo in {"a": ["blk", "pos", "total", "nfree", "f70", "len"], "b": ["len", "blk", "pos", "total", "nfree", "f70"], "c": ["blk", "f70", "pos", "total", "len", "nfree"]}.items():
    for pos_ in [0, 1, 2, 5, 6, 9]:
        dl = CORE3[:pos_] + SMALL + CORE3[pos_:]
        for nk in ["pre", "dd"]:
            for pk, (a, b) in {"LC": (LPRE, LPOST), "L": (LONLY, LONLYE)}.items():
                REPL["E%s%d%s%s" % (lo_k, pos_, nk, pk)] = [(ORIG, fn(dl, pre=a, post=b, nrest=NRV[nk], tpart=TP2, rest=REST_LEN, loadorder=lo))]
REST_NON = REST.replace("    n = adxb->f4c / adxb->f50;\n", "")
NS = {"n1": "    n = adxb->f4c / adxb->f50;\n", "n2": "    n = adxb->f50;\n    n = adxb->f4c / n;\n"}
CORE4 = ["t", "total", "f70", "nfill", "nfree", "nrest", "pos", "blk"]
for nk, nv in NS.items():
    for pos_ in [0, 5, 8]:
        dl = CORE4[:pos_] + SMALL + CORE4[pos_:]
        for drk in ["pre", "dd"]:
            for pk, (a, b) in {"LC": (LPRE, LPOST), "L": (LONLY, LONLYE)}.items():
                REPL["G%s_%d%s%s" % (nk, pos_, drk, pk)] = [(ORIG, fn(dl, pre=a, post=b, nrest=NRV[drk], tpart=TP2, rest=REST_NON, extra=nv))]
DLG = SMALL + CORE4
NRV2 = dict(NRV)
NRV2.update({
 "dd2": "    d = total - pos - 1;\n    nrest = (d + blk) / blk;\n",
 "dd3": "    d = total - pos;\n    d = d - 1;\n    nrest = (blk + d) / blk;\n",
 "dd4": "    d = total - pos;\n    d--;\n    nrest = (blk + d) / blk;\n",
 "dd5": "    d = (total - pos) - 1;\n    nrest = blk + d;\n    nrest /= blk;\n",
 "ex1": "    nrest = (blk + (total - pos - 1)) / blk;\n",
 "ex2": "    nrest = (total - pos - 1 + blk) / blk;\n",
 "ex3": "    nrest = (blk + (total - pos + -1)) / blk;\n",
})
PRS = {"LC": ["opt_common_subs", "opt_lifetimes"], "LCP": ["opt_common_subs", "opt_lifetimes", "opt_propagation"], "LCD": ["opt_common_subs", "opt_lifetimes", "opt_dead_assignments"], "LCPD": ["opt_common_subs", "opt_lifetimes", "opt_propagation", "opt_dead_assignments"]}
for nk, nv in NRV2.items():
    for pk, ps in PRS.items():
        a = "".join("#pragma %s off\n" % p for p in ps); b = "".join("#pragma %s reset\n" % p for p in ps)
        dl = DLG if "d =" in nv else [v for v in DLG if v != "d"]
        REPL["K%s_%s" % (nk, pk)] = [(ORIG, fn(dl, pre=a, post=b, nrest=nv, tpart=TP2, rest=REST_NON, extra=NS["n1"]))]
KPRE = "".join("#pragma %s off\n" % p for p in PRS["LCP"]); KPOST = "".join("#pragma %s reset\n" % p for p in PRS["LCP"])
B1 = "        dst = adxb->f5c + adxb->f68;\n"
B3 = "        fn_803C3E28(pd, adxb->f48, n, adxb->f5c + adxb->f68, NULL);\n"
assert REST_NON.count(B1) == 2 and B3 in REST_NON
BV = {
 "a": [(B1, "        dst = adxb->f5c;\n        dst += adxb->f68;\n"), (B3, "        dst = adxb->f5c;\n        dst += adxb->f68;\n        fn_803C3E28(pd, adxb->f48, n, dst, NULL);\n")],
 "b": [(B1, "        dst = adxb->f5c;\n        dst = dst + adxb->f68;\n"), (B3, "        dst = adxb->f5c;\n        dst = dst + adxb->f68;\n        fn_803C3E28(pd, adxb->f48, n, dst, NULL);\n")],
 "c": [(B1, "        dst = adxb->f5c;\n        dst += adxb->f68;\n")],
 "d": [(B1, "        dst = adxb->f5c;\n        dst += adxb->f68;\n"), (B3, "        dst = adxb->f5c + adxb->f68;\n        fn_803C3E28(pd, adxb->f48, n, dst, NULL);\n")],
}
for bk, bv in BV.items():
    r = REST_NON
    for a_, b_ in bv:
        r = r.replace(a_, b_)
    REPL["B" + bk] = [(ORIG, fn(DLG, pre=KPRE, post=KPOST, nrest=NRV["dd"], tpart=TP2, rest=r, extra=NS["n1"]))]
