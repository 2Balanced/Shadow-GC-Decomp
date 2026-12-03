import itertools
SCORE = ["fn_803F4D04"]
OLD = """    switch (w->x074) {
    case 2:
        if (type == 2 || type == 3) {
            r = 1;
        }
        break;
    case 3:
        if (type == 3) {
            r = 1;
        }
        break;
    case 4:
        break;
    }
    return r;"""
C = {
    "2": """    case 2:
        if (type == 2 || type == 3) {
            r = 1;
        }
        break;
""",
    "3": """    case 3:
        if (type == 3) {
            r = 1;
        }
        break;
""",
    "4": """    case 4:
        break;
""",
    "1": """    case 1:
        break;
""",
    "5": """    case 5:
        break;
""",
    "0": """    case 0:
        break;
""",
    "d": """    default:
        break;
""",
}
REPL = {}
for extra in ["", "1", "5", "0", "d", "15", "01"]:
    keys = ["2", "3", "4"] + list(extra)
    for perm in itertools.permutations(keys):
        if extra and perm[-1] not in extra and len(extra) == 1 and False:
            continue
        REPL["s" + "".join(perm)] = [(OLD, "    switch (w->x074) {\n" + "".join(C[k] for k in perm) + "    }\n    return r;")]
C["6"] = "    case 6:\n        break;\n"
C["7"] = "    case 7:\n        break;\n"
REPL = {}
for keys in ["23456", "234567", "234567d", "23456d", "234d56", "2345674"[:-1]]:
    REPL["t" + keys] = [(OLD, "    switch (w->x074) {\n" + "".join(C[k] for k in keys) + "    }\n    return r;")]
REPL["t2345_6"] = [(OLD, "    switch (w->x074) {\n" + C["2"] + C["3"] + "    case 4:\n    case 5:\n    case 6:\n        break;\n" + "    }\n    return r;")]
REPL = {}
for k, body in {
    "rr": "        r = r;\n        break;\n",
    "ret": "        return r;\n",
    "ret0": "        return 0;\n",
    "r0": "        r = 0;\n        break;\n",
    "semi": "        ;\n        break;\n",
    "blk": "        {\n        }\n        break;\n",
    "brk2": "        break;\n        break;\n",
}.items():
    REPL["u" + k] = [(OLD, "    switch (w->x074) {\n" + C["2"] + C["3"] + "    case 4:\n" + body + "    }\n    return r;")]
    REPL["v" + k] = [(OLD, "    switch (w->x074) {\n" + C["2"] + C["3"] + "    case 4:\n" + body + "    default:\n        break;\n    }\n    return r;")]
