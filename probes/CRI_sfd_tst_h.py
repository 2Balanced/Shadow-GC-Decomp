import itertools
SCORE = ["fn_803FEB30"]
L = {"help": "        help = tst->help.a;\n", "ot": "        ot = tst->ot.a;\n", "mt": "        mt = tst->mt.a;\n", "mtmax": "        mtmax = tst->f_188;\n"}
O = "".join(L[k] for k in ("help", "ot", "mt", "mtmax"))
REPL = {}
for p in itertools.permutations(L):
    REPL["o_" + "_".join(p)] = [(O, "".join(L[k] for k in p))]
