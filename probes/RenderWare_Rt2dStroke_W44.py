# Wave 44: the path stroke (fn_80476CF8): the flat colour's helper with its byte parameters in
# every order (retail loads green, blue, alpha, then red into r0), now that copy propagation is off.
import os, itertools
SCORE = ["fn_80476CF8"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dStroke.c"), encoding="utf-8").read()
_a = _src.index("static inline void R5VertexSetRGBA(")
_b = _src.index("\n}\n", _a) + 3
HOLD = _src[_a:_b]
CALL0 = """                R5VertexSetRGBA(&vertex[0], brush->colorCache.red, brush->colorCache.green,
                                brush->colorCache.blue, brush->colorCache.alpha);
"""
CALL1 = CALL0.replace("vertex[0]", "vertex[1]")
assert CALL0 in _src and CALL1 in _src
N = {"r": "red", "g": "green", "b": "blue", "a": "alpha"}
REPL = {}
for perm in itertools.permutations("rgba"):
    for st in ("rgba", "perm"):
        h = "static inline void R5VertexSetRGBA(RwIm3DVertex *vertex, " + ", ".join("u8 %s" % k for k in perm) + ") {\n"
        for k in (st if st == "rgba" else perm):
            h += "    vertex->color.%s = %s;\n" % (N[k], k)
        h += "}\n"
        def call(i):
            return "                R5VertexSetRGBA(&vertex[%d], " % i + ", ".join("brush->colorCache.%s" % N[k] for k in perm) + ");\n"
        REPL["".join(perm) + "_" + st] = [(HOLD, h), (CALL0, call(0)), (CALL1, call(1))]
