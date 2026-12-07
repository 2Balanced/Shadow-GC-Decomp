"""Wave 55 (R1): fn_8045D3A8: the strip held in a field of a local struct (a scalar-replaced field is
numbered in the optimizer's band, above the declared locals and parameters: colsim wants the strip
after the hoisted /3 constant v87), and the other walk values the same way."""
import os, re
SCORE = ["fn_8045D3A8"]
NL = chr(10)
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpTriStrip.c"), encoding="utf-8").read()
_a = _src.index("u32 fn_8045D3A8(TriStripList *strip,")
_b = _src.index("/* Builds the strips of one material", _a)
FN = _src[_a:_b]
HEAD = "    u32 count = 0;" + NL
BODY = FN[FN.index(HEAD) + len(HEAD):]


def strip_field(decl_first, form):
    body = re.sub(r"\bstrip\b", "w.strip" if form == "s" else "w[0]", BODY)
    d = ("    struct { TriStripList *strip; } w;" + NL) if form == "s" else ("    TriStripList *w[1];" + NL)
    a = ("    w.strip = strip;" + NL) if form == "s" else ("    w[0] = strip;" + NL)
    head = FN[:FN.index(HEAD)]
    if decl_first:
        return head + d + HEAD + body.replace("    TriStripEdge *alternate = NULL;" + NL, "    TriStripEdge *alternate = NULL;" + NL + a, 1)
    return head + HEAD + body.replace("    TriStripEdge *alternate = NULL;" + NL, "    TriStripEdge *alternate = NULL;" + NL + d + a, 1)


REPL = {"base": []}
for df in (0, 1):
    for form in ("s", "a"):
        REPL["%s%d" % (form, df)] = [(FN, strip_field(df, form))]
for k in list(REPL):
    if k == "base":
        continue
    for pg in ("opt_propagation off", "opt_lifetimes off", "opt_common_subs off", "opt_dead_assignments off"):
        new = REPL[k][0][1]
        nm = k + "_" + pg.split()[0][4:8]
        REPL[nm] = [(FN, "#pragma " + pg + NL + new + "#pragma " + pg.split()[0] + " reset" + NL)]
