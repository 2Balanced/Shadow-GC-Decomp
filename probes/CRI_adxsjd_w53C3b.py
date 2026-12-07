"""Wave 53 (C3): fn_803B67C0, block-local counters for the silence and take-back loops."""
import itertools
SCORE = ["fn_803B67C0"]
A = "void fn_803B67C0(AdxsjdObj *sjd) {\n"
B = "void fn_803B6C6C(AdxsjdObj *sjd) {\n"
DECL = "    ADXB adxb;\n    s32 i;\n    s32 n;\n    s32 m;\n    s32 len;\n"
S1 = "    if (sjd->fa0 > 0) {\n        fn_803BC218();\n"
S2 = "    if (sjd->fa4 > 0) {\n        fn_803BC218();\n"
REPL = {}
names = ["i", "n", "m", "len"]
for order in [("i", "n", "m", "len"), ("n", "i", "m", "len"), ("len", "m", "n", "i"), ("m", "len", "i", "n"), ("n", "m", "len", "i")]:
    d = "".join("        s32 %s;\n" % x for x in order)
    for which in ("both", "first", "second"):
        r = []
        keep = "    ADXB adxb;\n"
        if which == "first":
            keep += "".join("    s32 %s;\n" % x for x in ("i", "n", "m", "len"))
        if which == "second":
            keep += "".join("    s32 %s;\n" % x for x in ("i", "n", "m", "len"))
        r.append((DECL, keep))
        if which in ("both", "first"):
            r.append((S1, "    if (sjd->fa0 > 0) {\n" + d + "        fn_803BC218();\n"))
        if which in ("both", "second"):
            r.append((S2, "    if (sjd->fa4 > 0) {\n" + d + "        fn_803BC218();\n"))
        nm = which + "_" + "".join(o[0] for o in order)
        REPL[nm] = r
        REPL[nm + "_lo"] = r + [(A, "#pragma opt_lifetimes off\n" + A), (B, "#pragma opt_lifetimes reset\n" + B)]
def PP(*names):
    return [(A, "".join("#pragma %s off\n" % n for n in names) + A), (B, "".join("#pragma %s reset\n" % n for n in names) + B)]
REPL["base"] = []
REPL["lo"] = PP("opt_lifetimes")
REPL["po"] = PP("opt_propagation")
REPL["lopo"] = PP("opt_lifetimes", "opt_propagation")
