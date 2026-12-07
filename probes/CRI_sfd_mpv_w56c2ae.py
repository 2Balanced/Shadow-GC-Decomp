SCORE = ["fn_803F5858"]
CALL = "        SfdMpvTcNext(&tm->tc68, &tm->tcv);\n"
BODY = """        fld = tm->tc68.v.x1c + tm->tc68.v.x1e;
        fps = lbl_80518708[tm->tc68.v.rate];
        n = tm->tc68.v.tref + 1;
        n = tm->tc68.v.f + n;
        n += fld / 2;
        ODD1
        sec = n / fps;
        s = tm->tc68.v.s + sec;
        m = tm->tc68.v.m + s / 60;
        s = s % 60;
        h = tm->tc68.v.h + m / 60;
        m = m % 60;
        f = n - sec * fps;
        if (tm->tc68.v.drop != 0 && s == 0 && m % 10 != 0 && (f == 0 || f == 1)) {
            f = 2;
        }
        tm->tcv.rate = tm->tc68.v.rate;
        tm->tcv.drop = tm->tc68.v.drop;
        tm->tcv.h = h;
        tm->tcv.m = m;
        tm->tcv.s = s;
        tm->tcv.f = f;
        ODD2
"""
DECL = "    s32 fld;\n    if (on != 0 && t >= 0) {\n"
TC = """        {
            SfdMpvTc *tc = &tm->tc68;
"""
REPL = {
 "x1": [(CALL, BODY.replace("ODD1\n", "odd = fld % 2;\n").replace("        ODD2\n", "        tm->tcv.x1e = odd;\n")), (DECL, "    s32 fld;\n    s32 odd;\n    if (on != 0 && t >= 0) {\n")],
 "x2": [(CALL, BODY.replace("        ODD1\n", "").replace("        ODD2\n", "        tm->tcv.x1e = fld % 2;\n"))],
 "x3": [(CALL, BODY.replace("ODD1\n", "odd = fld % 2;\n").replace("        ODD2\n", "        tm->tcv.x1e = odd;\n")), (DECL, "    s32 odd;\n    s32 fld;\n    if (on != 0 && t >= 0) {\n")],
 "x4": [(CALL, BODY.replace("ODD1\n", "odd = fld % 2;\n").replace("        ODD2\n", "        tm->tcv.x1e = odd;\n")), ("    s32 fps;\n    s32 n;\n", "    s32 fps;\n    s32 odd;\n    s32 n;\n")],
}
