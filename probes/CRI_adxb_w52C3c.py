import itertools
SCORE = ["fn_803BA638"]
OLD = "    t = adxb->f70 + (blk - 1);\n    nfill = t / blk;\n    pad = (blk - 1) - t % blk;\n"
NR0 = "    nrest = (total - pos - 1 + blk) / blk;\n"
IF0 = "    if (nfill < nrest && pos + nrest * blk - pad < total) {\n"
DECL0 = "    void *pd;\n"
TS = {
 "A": "    t = blk - 1;\n    pad = t;\n    t += adxb->f70;\n    nfill = t / blk;\n    pad -= t % blk;\n",
 "C": "    t = blk - 1;\n    t = adxb->f70 + t;\n    nfill = t / blk;\n    pad = (blk - 1) - t % blk;\n",
 "O": OLD,
}
NRS = {"n0": NR0, "n2": "    nrest = total - pos - 1;\n    nrest = (blk + nrest) / blk;\n"}
IFS = {
 "i1": ("    m = nrest * blk;\n" + IF0.replace("nrest * blk", "m"), "    s32 m;\n"),
 "i2": ("    m = pos + nrest * blk;\n" + IF0.replace("pos + nrest * blk", "m"), "    s32 m;\n"),
 "i3": ("    m = nrest * blk;\n" + IF0.replace("nrest * blk", "m"), ""),
}
REPL = {}
for (a, av), (b, bv), (c, (cv, dv)) in itertools.product(TS.items(), NRS.items(), IFS.items()):
    r = [(OLD, av), (NR0, bv), (IF0, cv)]
    if dv:
        r.append((DECL0, DECL0 + dv))
    else:
        r.append(("    s32 n;\n    void *pd;\n", "    s32 m;\n    s32 n;\n    void *pd;\n"))
    REPL[a + b + c] = r
FN = "void fn_803BA638(ADXB adxb) {\n"
END = "        fn_803C3E28(pd, adxb->f48, n, adxb->f5c + adxb->f68, NULL);\n        fn_803C3DA0(pd);\n    }\n}\n"
base = dict(REPL)
for k in ("Cn2i1", "Cn2i2", "An0i1", "On0i1", "Cn0i1"):
    r = base[k]
    REPL[k + "P"] = [("void fn_803BA638(ADXB adxb);\n", "void fn_803BA638(ADXB adxb);\n"), (FN, "#pragma opt_common_subs off\n" + FN), (END, END + "#pragma opt_common_subs reset\n")] + r
C1 = "        fn_803C3DF4(pd, adxb->f48, n * 2, adxb->f5c + adxb->f68, adxb->f5c + adxb->f68 + adxb->f64);\n"
C2 = "        fn_803C3DC0(pd, adxb->f48, n, adxb->f5c + adxb->f68, adxb->f5c + adxb->f68 + adxb->f64);\n"
C3 = "        fn_803C3E28(pd, adxb->f48, n, adxb->f5c + adxb->f68, NULL);\n"
for k in ("Cn0i1P", "An0i1P", "Cn2i1P"):
    r = REPL[k]
    fx = [("    t = blk - 1;\n    t = adxb->f70 + t;\n", "    t = blk - 1;\n    t = f70 + t;\n"), ("    t = blk - 1;\n    pad = t;\n    t += adxb->f70;\n", "    t = blk - 1;\n    pad = t;\n    t += f70;\n"),
          ("    if (adxb->f70 < nfree) {\n", "    if (f70 < nfree) {\n")]
    fx = fx[1:] if k[0] == "A" else fx[:1] + fx[2:]
    REPL[k + "x"] = r + [("    s32 nfree = adxb->f6c;\n", "    s32 nfree = adxb->f6c;\n    s32 f70 = adxb->f70;\n")] + fx
    REPL[k + "xb"] = r + [("    s32 blk = adxb->f58;\n", "    s32 blk = adxb->f58;\n    s32 f70 = adxb->f70;\n")] + fx
    dp = [(C1, "        dst = adxb->f5c + adxb->f68;\n        fn_803C3DF4(pd, adxb->f48, n * 2, dst, dst + adxb->f64);\n"),
          (C2, "        dst = adxb->f5c + adxb->f68;\n        fn_803C3DC0(pd, adxb->f48, n, dst, dst + adxb->f64);\n"),
          ("    void *pd;\n", "    void *pd;\n    s16 *dst;\n")]
    REPL[k + "xd"] = REPL[k + "x"] + dp
    REPL[k + "xbd"] = REPL[k + "xb"] + dp
for nk, nv in NRS.items():
    pass
NRS2 = {"n0": NR0, "n2": "    nrest = total - pos - 1;\n    nrest = (blk + nrest) / blk;\n",
        "n4": "    nrest = total - pos;\n    nrest = (blk + (nrest - 1)) / blk;\n",
        "n5": "    nrest = (blk + ((total - pos) - 1)) / blk;\n",
        "n6": "    nrest = (blk + (total - pos - 1)) / blk;\n"}
for nk, nv in NRS2.items():
    for dk, decl in (("x", ("    s32 nfree = adxb->f6c;\n", "    s32 nfree = adxb->f6c;\n    s32 f70 = adxb->f70;\n")),
                     ("xb", ("    s32 blk = adxb->f58;\n", "    s32 blk = adxb->f58;\n    s32 f70 = adxb->f70;\n"))):
        REPL["Z" + nk + dk] = [(FN, "#pragma opt_common_subs off\n" + FN), (END, END + "#pragma opt_common_subs reset\n"),
            (OLD, "    t = blk - 1;\n    pad = t;\n    t = f70 + t;\n    nfill = t / blk;\n    pad -= t % blk;\n"),
            (NR0, nv), (IF0, "    m = nrest * blk;\n" + IF0.replace("nrest * blk", "m")), (DECL0, DECL0 + "    s32 m;\n"),
            decl, ("    if (adxb->f70 < nfree) {\n", "    if (f70 < nfree) {\n")] + dp
TF = {"A": "    t = blk - 1;\n    pad = t;\n    t += f70;\n    nfill = t / blk;\n    pad -= t % blk;\n",
      "A2": "    pad = t = blk - 1;\n    t += f70;\n    nfill = t / blk;\n    pad -= t % blk;\n",
      "A3": "    t = blk - 1;\n    pad = t;\n    t = t + f70;\n    nfill = t / blk;\n    pad -= t % blk;\n",
      "A4": "    t = blk - 1;\n    pad = t;\n    t += f70;\n    nfill = t / blk;\n    pad = pad - t % blk;\n"}
for tk, tv in TF.items():
    for nk, nv in NRS2.items():
        for dk, decl in (("x", ("    s32 nfree = adxb->f6c;\n", "    s32 nfree = adxb->f6c;\n    s32 f70 = adxb->f70;\n")),
                         ("xb", ("    s32 blk = adxb->f58;\n", "    s32 blk = adxb->f58;\n    s32 f70 = adxb->f70;\n"))):
            REPL["Y" + tk + nk + dk] = [(FN, "#pragma opt_common_subs off\n" + FN), (END, END + "#pragma opt_common_subs reset\n"),
                (OLD, tv), (NR0, nv), (IF0, "    m = nrest * blk;\n" + IF0.replace("nrest * blk", "m")), (DECL0, DECL0 + "    s32 m;\n"),
                decl, ("    if (adxb->f70 < nfree) {\n", "    if (f70 < nfree) {\n")] + dp
