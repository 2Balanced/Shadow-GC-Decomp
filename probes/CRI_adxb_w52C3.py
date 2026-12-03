import itertools
SCORE = ["fn_803BA638"]
T0 = "    t = adxb->f70 + (blk - 1);\n"
NR0 = "    nrest = (total - pos - 1 + blk) / blk;\n"
TS = {"t0": T0, "t1": "    t = blk - 1;\n    t = adxb->f70 + t;\n", "t2": "    t = blk - 1;\n    t += adxb->f70;\n"}
NRS = {"n0": NR0, "n1": "    nrest = (blk + (total - pos - 1)) / blk;\n", "n2": "    nrest = total - pos - 1;\n    nrest = (blk + nrest) / blk;\n",
       "n3": "    nrest = (total - pos - 1);\n    nrest += blk;\n    nrest /= blk;\n"}
REPL = {}
for (a, av), (b, bv) in itertools.product(TS.items(), NRS.items()):
    REPL[a + b] = [(T0, av), (NR0, bv)]
