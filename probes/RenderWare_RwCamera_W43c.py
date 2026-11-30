# Wave 43: the parallel frustum (fn_80484C10) with `#pragma opt_propagation off`: a local search
# over the float locals' declaration order from CAM_SEED (comma-separated names): every swap of
# two names and every move of one name.
import os
NL = chr(10)
SCORE = ["fn_80484C10"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwCamera.c"), encoding="utf-8").read()
HEAD = "void fn_80484C10(RwCamera *camera) {"
_a = _src.index(HEAD)
_b = _src.index(NL + "}" + NL, _a) + 3
OLD = _src[_a:_b]
DECL = """    f32 x0, x1, y0, y1;
    f32 nearZ, farZ;
    f32 nearX, nearY, farX, farY;
    f32 offX, offY;
"""
assert DECL in OLD
seed = os.environ.get("CAM_SEED", "x1,x0,farY,y1,y0,farX,nearZ,farZ,nearX,offX,offY,nearY").split(",")
cands = {",".join(seed)}
n = len(seed)
for i in range(n):
    for j in range(i + 1, n):
        o = seed[:]
        o[i], o[j] = o[j], o[i]
        cands.add(",".join(o))
    for j in range(n):
        if i != j:
            o = seed[:]
            v = o.pop(i)
            o.insert(j, v)
            cands.add(",".join(o))
REPL = {}
for c in sorted(cands):
    o = c.split(",")
    decl = "".join("    f32 %s;%s" % (v, NL) for v in o)
    body = "#pragma opt_propagation off" + NL + OLD.replace(DECL, decl) + "#pragma opt_propagation reset" + NL
    REPL["o_" + "_".join(o)] = [(OLD, body)]
# the negated offset in a local of its own, or read negated
BEST = "x1,x0,farY,y1,y0,farX,nearZ,farZ,nearX,offX,offY,nearY".split(",")
NEG_OLD1 = "    nearX = (1.0f - nearZ) * -offX;\n"
NEG_OLD2 = "    farX = (1.0f - farZ) * -offX;\n"
assert NEG_OLD1 in OLD and NEG_OLD2 in OLD
for pos in range(len(BEST) + 1):
    o = BEST[:]
    o.insert(pos, "negX")
    decl = "".join("    f32 %s;%s" % (v, NL) for v in o)
    body = OLD.replace(DECL, decl).replace(NEG_OLD1, "    negX = -offX;\n    nearX = (1.0f - nearZ) * negX;\n").replace(NEG_OLD2, "    farX = (1.0f - farZ) * negX;\n")
    REPL["neg_%02d" % pos] = [(OLD, "#pragma opt_propagation off" + NL + body + "#pragma opt_propagation reset" + NL)]
# local search over the order with the negated offset's local (seed CAM_SEED2)
seed2 = os.environ.get("CAM_SEED2", "")
if seed2:
    seed2 = seed2.split(",")
    c2 = {",".join(seed2)}
    n2 = len(seed2)
    for i in range(n2):
        for j in range(i + 1, n2):
            o = seed2[:]
            o[i], o[j] = o[j], o[i]
            c2.add(",".join(o))
        for j in range(n2):
            if i != j:
                o = seed2[:]
                v = o.pop(i)
                o.insert(j, v)
                c2.add(",".join(o))
    REPL = {}
    for c in sorted(c2):
        o = c.split(",")
        decl = "".join("    f32 %s;%s" % (v, NL) for v in o)
        body = OLD.replace(DECL, decl).replace(NEG_OLD1, "    negX = -offX;\n    nearX = (1.0f - nearZ) * negX;\n").replace(NEG_OLD2, "    farX = (1.0f - farZ) * negX;\n")
        REPL["s2_" + "_".join(o)] = [(OLD, "#pragma opt_propagation off" + NL + body + "#pragma opt_propagation reset" + NL)]
