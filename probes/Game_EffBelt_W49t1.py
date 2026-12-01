"""Wave 49 (t1, tools/schedtrace.py): Impl::Draw. The loop bodies are scheduled a second time after
allocation because a peephole deletes the alpha's clrlwi (an int narrowed to the setter's u8 parameter)
between the two passes; that second pass puts z's load before y's. The alpha parameter as int/u32
(no narrowing), with each order of the colour parameters; "f_": the float alpha passed straight to the u8
parameter (no int step: 23 -> 15 rows, the loop bodies are scheduled once)."""
import itertools
SCORE = ["Draw__Q34Test7EffBelt4ImplFv"]
S0 = """inline void RwIm3DVertexSetRGBA(RwIm3DVertex *vert, u8 r, u8 g, u8 b, u8 a) {
    vert->color[0] = r;
    vert->color[1] = g;
    vert->color[2] = b;
    vert->color[3] = a;
}
"""
C1 = "RwIm3DVertexSetRGBA(vertex, m_color.m_r, m_color.m_g, m_color.m_b,\n                                    (int)newest->m_alpha);"
C2 = "RwIm3DVertexSetRGBA(vertex, m_color.m_r, m_color.m_g, m_color.m_b,\n                                    (int)point->m_alpha);"
REPL = {}
N = ["r", "g", "b", "a"]
SRC = {"r": "m_color.m_r", "g": "m_color.m_g", "b": "m_color.m_b"}
for at in ("int", "u32", "u8", "f"):
    for perm in itertools.permutations(range(4)):
        names = [N[i] for i in perm]
        sig = "inline void RwIm3DVertexSetRGBA2(RwIm3DVertex *vert, %s) {\n" % ", ".join((at if n == "a" else "u8") + " " + n for n in names)
        body = "    vert->color[0] = r;\n    vert->color[1] = g;\n    vert->color[2] = b;\n    vert->color[3] = a;\n}\n"
        def call(alpha, names=names):
            return "RwIm3DVertexSetRGBA2(vertex, %s);" % ", ".join(SRC.get(n, alpha) for n in names)
        if at == "f":
            sig = sig.replace("f a", "u8 a")
            REPL["%s_%s" % (at, "".join(names))] = [(S0, S0 + sig + body), (C1, call("newest->m_alpha")), (C2, call("point->m_alpha"))]
        else:
            REPL["%s_%s" % (at, "".join(names))] = [(S0, S0 + sig + body), (C1, call("(int)newest->m_alpha")), (C2, call("(int)point->m_alpha"))]
