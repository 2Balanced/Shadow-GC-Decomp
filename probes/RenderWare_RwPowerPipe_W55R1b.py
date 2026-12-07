"""Wave 55 (R1): fn_8049C1E0: the sizes as fields of a local struct or elements of a local array
(scalar-replaced by the optimizer, so numbered after the front end's temporaries?)."""
import re, os
SCORE = ["fn_8049C1E0"]
NL = chr(10)
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwPowerPipe.c"), encoding="utf-8").read()
_a = _src.index("RwDlPipeline *fn_8049C1E0(RwDlPipeline *pipeline) {")
_b = _src.index("fail:" + NL + "    fn_8049BA30(pipeline, pipeline);", _a)
FN = _src[_a:_b]
SORTDECL = "            RwUInt32 sortSize;" + NL


def sub(names, decl, fmt):
    t = FN
    for n in names:
        t = t.replace("            RwUInt32 %s;" % n + NL, "", 1)
        t = re.sub(r"\b%s\b" % n, fmt % n, t)
    return [(FN, t.replace(SORTDECL, SORTDECL + decl, 1))]


REPL = {"base": []}
for combo in (["tempSize"], ["blockSize"], ["tempSize", "blockSize"], ["blockSize", "tempSize"]):
    nm = "s_" + "_".join(c[:2] for c in combo)
    fields = "".join("RwUInt32 %s; " % c for c in combo)
    REPL[nm] = sub(combo, "            struct { %s} sz;" % fields + NL, "sz.%s")
    t = FN
    for k, c in enumerate(combo):
        t = t.replace("            RwUInt32 %s;" % c + NL, "", 1)
        t = re.sub(r"\b%s\b" % c, "sz[%d]" % k, t)
    t = t.replace(SORTDECL, SORTDECL + "            RwUInt32 sz[%d];" % len(combo) + NL, 1)
    REPL["a_" + nm[2:]] = [(FN, t)]
