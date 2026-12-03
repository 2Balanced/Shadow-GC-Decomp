import itertools
SCORE = ["fn_803BA638"]
OLD = "    t = adxb->f70 + (blk - 1);\n    nfill = t / blk;\n    pad = (blk - 1) - t % blk;\n"
NR0 = "    nrest = (total - pos - 1 + blk) / blk;\n"
TS = {
 "A": "    t = blk - 1;\n    pad = t;\n    t += adxb->f70;\n    nfill = t / blk;\n    pad -= t % blk;\n",
 "B": "    pad = blk - 1;\n    t = adxb->f70 + pad;\n    nfill = t / blk;\n    pad = pad - t % blk;\n",
 "C": "    t = blk - 1;\n    t = adxb->f70 + t;\n    nfill = t / blk;\n    pad = (blk - 1) - t % blk;\n",
 "D": "    pad = blk - 1;\n    t = adxb->f70 + pad;\n    nfill = t / blk;\n    pad -= t % blk;\n",
 "E": "    t = blk - 1;\n    pad = t;\n    t = adxb->f70 + t;\n    nfill = t / blk;\n    pad = pad - t % blk;\n",
}
NRS = {"n0": NR0, "n2": "    nrest = total - pos - 1;\n    nrest = (blk + nrest) / blk;\n",
       "n4": "    nrest = total - pos;\n    nrest = (blk + (nrest - 1)) / blk;\n",
       "n5": "    nrest = (blk + ((total - pos) - 1)) / blk;\n"}
REPL = {}
for (a, av), (b, bv) in itertools.product(TS.items(), NRS.items()):
    REPL[a + b] = [(OLD, av), (NR0, bv)]
