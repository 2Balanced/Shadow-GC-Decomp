import itertools
SCORE = ["fn_803BA2C8"]
OLD = "            t = blk - 1;\n            t = adxb->f70 + t;\n            pad = (blk - 1) - t % blk;\n"
TS = {"a": "            pad = t = blk - 1;\n            t += adxb->f70;\n            pad -= t % blk;\n",
      "b": "            t = blk - 1;\n            pad = t;\n            t += adxb->f70;\n            pad -= t % blk;\n",
      "c": "            t = blk - 1;\n            pad = t;\n            t = adxb->f70 + t;\n            pad -= t % blk;\n",
      "d": "            t = blk - 1;\n            pad = t;\n            t = adxb->f70 + t;\n            pad = pad - t % blk;\n"}
OC = "            if (t / blk * adxb->f50 <= nblk) {\n"
CS = {"0": OC, "1": "            if (adxb->f50 * (t / blk) <= nblk) {\n"}
REPL = {}
for (a, av), (c, cv) in itertools.product(TS.items(), CS.items()):
    REPL[a + c] = [(OLD, av), (OC, cv)]
FN = "void fn_803BA2C8(ADXB adxb) {\n"
E = "            adxb->stat = 3;\n        }\n    }\n}\n"
for k in list(REPL):
    REPL[k + "P"] = REPL[k] + [(FN, "#pragma opt_common_subs off\n" + FN), (E, E + "#pragma opt_common_subs reset\n")]
REPL["P"] = [(FN, "#pragma opt_common_subs off\n" + FN), (E, E + "#pragma opt_common_subs reset\n")]
