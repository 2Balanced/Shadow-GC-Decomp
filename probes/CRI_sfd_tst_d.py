import itertools
SCORE = ["fn_803FEB30"]
D = "    s64 help;\n    s64 mt;\n    s64 ot;\n    s64 mtmax;\n    s32 msec;\n"
L = {"help": "    s64 help;\n", "mt": "    s64 mt;\n", "ot": "    s64 ot;\n", "mtmax": "    s64 mtmax;\n", "msec": "    s32 msec;\n"}
REPL = {}
for p in itertools.permutations(["help", "mt", "ot", "mtmax", "msec"]):
    REPL["d_" + "_".join(p)] = [(D, "".join(L[k] for k in p))]
