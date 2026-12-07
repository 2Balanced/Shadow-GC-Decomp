"""Wave 57 (agent G1): fn_80025E2C. Per-function optimization levels (wave 56 lever) with and
without the propagation pragma: ol1 270 rows, ol2 27 (no web split for the second m), ol3 13
(= cur), ol3 without propagation off 55. Common subexpressions off: 294 / 278 rows (the abs
blocks change). The absolute value as a macro (the nearest point's ?: form) in
the tests and the maxima (t, tm, tm2, m): 13 rows each."""
import os, re
SCORE = ["fn_80025E2C"]
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "Game", "UnkSphereTriangle_8002483C.cpp")).read()
_m = re.search(r"#pragma opt_propagation off\r?\nextern \"C\" bool fn_80025E2C.*?#pragma opt_propagation reset\r?\n", _src, re.S)
OLD = _m.group(0).replace("\r\n", "\n")
MAC = "#define ABS(x) ((x) >= 0.0f ? (x) : -(x))\n"
def tests(s):
    for v in ("eps", "eps2"):
        for c in "xyz":
            s = s.replace("Abs(n.%s) <= %s" % (c, v), "ABS(n.%s) <= %s" % (c, v))
    return s
def maxes(s, form):
    for p in "abc":
        for c in "xyz":
            s = s.replace("float(Abs(%s->%s))" % (p, c), form % (p, c))
    return s
REPL = {"cur": []}
REPL["t"] = [(OLD, MAC + tests(OLD))]
REPL["tm"] = [(OLD, MAC + maxes(tests(OLD), "float(ABS(%s->%s))"))]
REPL["tm2"] = [(OLD, MAC + maxes(tests(OLD), "ABS(%s->%s)"))]
REPL["m"] = [(OLD, MAC + maxes(OLD, "float(ABS(%s->%s))"))]
