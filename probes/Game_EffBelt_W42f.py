"""Wave 42: EffBelt::Impl::Draw - the position components and the colour bytes read into locals first."""
SCORE = ["Draw__Q34Test7EffBelt4ImplFv"]
def P(who):
    return ("                float x = %s->m_position.x + side.x;\n                float y = %s->m_position.y + side.y;\n                float z = %s->m_position.z + side.z;\n" % (who, who, who))
def PL(who, order="xyz"):
    d = {"x": "                float px = %s->m_position.x;\n" % who, "y": "                float py = %s->m_position.y;\n" % who, "z": "                float pz = %s->m_position.z;\n" % who}
    return "".join(d[k] for k in order) + "                float x = px + side.x;\n                float y = py + side.y;\n                float z = pz + side.z;\n"
C1 = "                RwIm3DVertexSetRGBA(vertex, m_color.m_r, m_color.m_g, m_color.m_b,\n                                    (int)newest->m_alpha);\n"
C2 = C1.replace("newest", "point")
def CL(who, order="rgb"):
    d = {"r": "                u8 red = m_color.m_r;\n", "g": "                u8 green = m_color.m_g;\n", "b": "                u8 blue = m_color.m_b;\n"}
    return "".join(d[k] for k in order) + "                RwIm3DVertexSetRGBA(vertex, red, green, blue, (int)%s->m_alpha);\n" % who
REPL = {}
for o in ("xyz", "xzy", "zyx", "yxz"):
    REPL["pl_" + o] = [(P("newest"), PL("newest", o)), (P("point"), PL("point", o))]
for o in ("rgb", "gbr", "bgr", "grb"):
    REPL["cl_" + o] = [(C1, CL("newest", o)), (C2, CL("point", o))]
REPL["pl_cl_gbr"] = [(P("newest"), PL("newest")), (P("point"), PL("point")), (C1, CL("newest", "gbr")), (C2, CL("point", "gbr"))]
