"""Wave 51 (M7): InitTextCast textured branch: x0, pw, x1 and scale each a variable or written out (2^4 combinations), after j_a (W51g)."""
import itertools
SCORE = ["InitTextCast__Q24Chao3CSDFPQ34Chao3CSD5SCastPCQ34Chao3CSD9SCastInfoPCQ34Chao3CSD10SSceneInfoPv"]
OLD = """            float x0 = info->m_corners[0].m_x + x;
            float pw = size->m_x * (pat->m_uv[1].m_x - pat->m_uv[0].m_x);
            float x1 = pw + x0;
            float scale = size->m_y * (pat->m_uv[1].m_y - pat->m_uv[0].m_y) / height;
            q[0].m_pos.m_x = x0;
            q[0].m_pos.m_y = info->m_corners[0].m_y * scale;
            q[0].m_color = cast->m_cornerColors[0];
            q[0].m_uv.m_x = pat->m_uv[0].m_x;
            q[0].m_uv.m_y = pat->m_uv[0].m_y;
            q[1].m_pos.m_x = x0;
            q[1].m_pos.m_y = info->m_corners[1].m_y * scale;
            q[1].m_color = cast->m_cornerColors[1];
            q[1].m_uv.m_x = pat->m_uv[0].m_x;
            q[1].m_uv.m_y = pat->m_uv[1].m_y;
            q[2].m_pos.m_x = x1;
            q[2].m_pos.m_y = info->m_corners[2].m_y * scale;
            q[2].m_color = cast->m_cornerColors[2];
            q[2].m_uv.m_x = pat->m_uv[1].m_x;
            q[2].m_uv.m_y = pat->m_uv[0].m_y;
            q[3].m_pos.m_x = x1;
            q[3].m_pos.m_y = info->m_corners[3].m_y * scale;
"""
def make(vx0, vpw, vx1, vsc):
    X0 = "x0" if vx0 else "(info->m_corners[0].m_x + x)"
    PW = "pw" if vpw else "(size->m_x * (pat->m_uv[1].m_x - pat->m_uv[0].m_x))"
    X1 = "x1" if vx1 else "%s + %s" % (PW, X0)
    SC = "scale" if vsc else "(size->m_y * (pat->m_uv[1].m_y - pat->m_uv[0].m_y) / height)"
    s = ""
    if vx0: s += "            float x0 = info->m_corners[0].m_x + x;\n"
    if vpw: s += "            float pw = size->m_x * (pat->m_uv[1].m_x - pat->m_uv[0].m_x);\n"
    if vx1: s += "            float x1 = %s + %s;\n" % (PW, X0)
    if vsc: s += "            float scale = size->m_y * (pat->m_uv[1].m_y - pat->m_uv[0].m_y) / height;\n"
    body = OLD.split("\n", 4)[4]
    body = body.replace("= x0;", "= %s;" % X0).replace("= x1;", "= %s;" % X1).replace("* scale;", "* %s;" % SC)
    return [(OLD, s + body)]
REPL = {"base": []}
for c in itertools.product((1, 0), repeat=4):
    if c == (1, 1, 1, 1):
        continue
    REPL["v" + "".join(map(str, c))] = make(*c)
