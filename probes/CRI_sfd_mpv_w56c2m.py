SCORE = ["fn_803F42F4"]
SK = "        skip = si.c1.len + si.c2.len;\n        skip = skip - 3;\n        skip = (skip > 0) ? skip : 0;\n"
def c1(v):
    return "        %s = si.c1.len + si.c2.len;\n        %s = %s - 3;\n        %s = (%s > 0) ? %s : 0;\n        skip = %s;\n" % (v, v, v, v, v, v, v)
def c3(v):
    return "        skip = si.c1.len + si.c2.len;\n        skip = skip - 3;\n        %s = (skip > 0) ? skip : 0;\n        skip = %s;\n" % (v, v)
def c5(v):
    return "        %s = si.c1.len + si.c2.len;\n        %s = %s - 3;\n        skip = %s = (%s > 0) ? %s : 0;\n" % (v, v, v, v, v, v)
REPL = {}
for v in ("n1", "n2", "lim", "i", "k", "t", "nz"):
    REPL["c1" + v] = [(SK, c1(v))]
    REPL["c3" + v] = [(SK, c3(v))]
    REPL["c5" + v] = [(SK, c5(v))]
