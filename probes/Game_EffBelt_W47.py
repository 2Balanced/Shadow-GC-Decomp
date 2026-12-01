"""Wave 47 (g3): Impl::Draw. Trace: the setter's g and b are inline parameters (low numbers), the red
a back-end temporary; retail loads g, b, r. Setter parameter orders with the call's argument order."""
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
for perm in itertools.permutations(range(4)):
    names = [N[i] for i in perm]
    sig = "inline void RwIm3DVertexSetRGBA2(RwIm3DVertex *vert, %s) {\n" % ", ".join("u8 " + n for n in names)
    body = "    vert->color[0] = r;\n    vert->color[1] = g;\n    vert->color[2] = b;\n    vert->color[3] = a;\n}\n"
    def call(alpha):
        return "RwIm3DVertexSetRGBA2(vertex, %s);" % ", ".join(SRC.get(n, alpha) for n in names)
    REPL["p" + "".join(names)] = [(S0, S0 + sig + body), (C1, call("(int)newest->m_alpha")), (C2, call("(int)point->m_alpha"))]
# the colour bytes read into locals first, in an order of their own, with each setter order
LOC = {"gb": ["g", "b"], "gbr": ["g", "b", "r"], "rgb": ["r", "g", "b"], "bg": ["b", "g"]}
for lk, lv in LOC.items():
    for perm in itertools.permutations(range(4)):
        names = [N[i] for i in perm]
        sig = "inline void RwIm3DVertexSetRGBA2(RwIm3DVertex *vert, %s) {\n" % ", ".join("u8 " + n for n in names)
        body = "    vert->color[0] = r;\n    vert->color[1] = g;\n    vert->color[2] = b;\n    vert->color[3] = a;\n}\n"
        pre = "".join("u8 c%s = %s;\n                " % (n, SRC[n]) for n in lv)
        def call(alpha):
            return pre + "RwIm3DVertexSetRGBA2(vertex, %s);" % ", ".join(("c" + n if n in lv else SRC[n]) if n != "a" else alpha for n in names)
        REPL["l%s_p%s" % (lk, "".join(names))] = [(S0, S0 + sig + body), (C1, call("(int)newest->m_alpha")), (C2, call("(int)point->m_alpha"))]
# a colour byte read through an inline function is evaluated ahead of the statement
GET = "inline u8 ColorByte(const u8 &c) {\n    return c;\n}\n"
for combo in ["g", "b", "r", "gb", "gr", "br", "gbr"]:
    def call(alpha, combo=combo):
        args = [("ColorByte(%s)" % SRC[n]) if n in combo else SRC[n] for n in "rgb"]
        return "RwIm3DVertexSetRGBA(vertex, %s,\n                                    %s);" % (", ".join(args), alpha)
    REPL["get_" + combo] = [(S0, S0 + GET), (C1, call("(int)newest->m_alpha")), (C2, call("(int)point->m_alpha"))]
GET2 = "inline u8 ColorG(const UnkColor_8040D2EC *c) {\n    return c->m_g;\n}\ninline u8 ColorB(const UnkColor_8040D2EC *c) {\n    return c->m_b;\n}\ninline u8 ColorR(const UnkColor_8040D2EC *c) {\n    return c->m_r;\n}\n"
for combo in ["g", "b", "gb"]:
    def call(alpha, combo=combo):
        args = [("Color%s(&m_color)" % n.upper()) if n in combo else SRC[n] for n in "rgb"]
        return "RwIm3DVertexSetRGBA(vertex, %s,\n                                    %s);" % (", ".join(args), alpha)
    REPL["getp_" + combo] = [(S0, S0 + GET2), (C1, call("(int)newest->m_alpha")), (C2, call("(int)point->m_alpha"))]
