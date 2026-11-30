# Wave 43: the parallel frustum (fn_80484C10): `#pragma opt_propagation off` (22 rows to 20) x
# sampled declaration orders of its float locals, one per line.
import os, random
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
NAMES = ["x0", "x1", "y0", "y1", "nearZ", "farZ", "nearX", "nearY", "farX", "farY", "offX", "offY"]
rnd = random.Random(4380)
orders = [NAMES[:], NAMES[::-1]]
for _ in range(1500):
    o = NAMES[:]
    rnd.shuffle(o)
    orders.append(o)
REPL = {}
for n, o in enumerate(orders):
    decl = "".join("    f32 %s;%s" % (v, NL) for v in o)
    for pk in ("prop", "none"):
        body = OLD.replace(DECL, decl)
        if pk == "prop":
            body = "#pragma opt_propagation off" + NL + body + "#pragma opt_propagation reset" + NL
        REPL["%s_%04d" % (pk, n)] = [(OLD, body)]
ORDERS = orders
