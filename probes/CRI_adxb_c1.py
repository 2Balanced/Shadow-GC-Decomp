import itertools
NL = chr(10)
ORIG = open("build/t/a638.txt").read()
T0 = """    t = adxb->f70 + (blk - 1);
    nfill = t / blk;
    pad = (blk - 1) - t % blk;
    nrest = (total - pos - 1 + blk) / blk;
"""
TS = {
 "a": T0,
 "b": """    t = adxb->f70 + (blk - 1);
    nfill = t / blk;
    pad = (blk - 1) - t % blk;
    nrest = (blk + (total - pos - 1)) / blk;
""",
 "c": """    t = blk - 1;
    pad = t;
    t = adxb->f70 + t;
    nfill = t / blk;
    pad -= t % blk;
    nrest = (blk + (total - pos - 1)) / blk;
""",
 "d": """    t = blk - 1;
    t = adxb->f70 + t;
    nfill = t / blk;
    pad = (blk - 1) - t % blk;
    nrest = (blk + (total - pos - 1)) / blk;
""",
 "e": """    pad = blk - 1;
    t = adxb->f70 + pad;
    nfill = t / blk;
    pad = pad - t % blk;
    nrest = (blk + ((total - pos) - 1)) / blk;
""",
}
POSDECL = "    s32 pos = adxb->f68;\n"
REPL = {}
for (k, v), pr, pv in itertools.product(TS.items(), ("", "opt_common_subs", "opt_propagation"), (0, 1, 2)):
    txt = ORIG.replace(T0, v)
    if pv == 1:
        txt = txt.replace(POSDECL, "").replace("total - pos", "total - adxb->f68").replace("pos + nrest", "adxb->f68 + nrest")
    if pv == 2:
        txt = txt.replace(POSDECL, "    s32 pos;\n").replace("    s32 nfree = adxb->f6c;\n", "    s32 nfree = adxb->f6c;\n").replace("    void *pd;\n", "    void *pd;\n\n    pos = adxb->f68;")
    if pr:
        txt = "#pragma %s off\n" % pr + txt + "#pragma %s reset\n" % pr
    REPL["%s_%s_%d" % (k, pr, pv)] = [(ORIG, txt)]
SCORE = ["fn_803BA638"]
