# wave 59 C2: fn_803F5858 - n's two webs merged by opt_lifetimes off, with inline decl orders.
SCORE = ["fn_803F5858", "fn_803F6A70"]
F0 = "void fn_803F5858(SfdMpvHn *hn, SfdMpvPic *pic, s64 t, s32 on) {"
F1 = "void fn_803F567C(s64 t, s32 rate, s32 drop, s32 bias, SfdMpvTcv *tc) {"
DECL = """    s32 m;
    s32 fld;
    s32 n;
    s32 s;
    s32 h;
    s32 odd;
    s32 fps;
    s32 f;
    fps = lbl_80518708[tc->v.rate];
"""
def prag(p):
    return [(F0, "#pragma " + p + " off\n" + F0), (F1, "#pragma " + p + " reset\n" + F1)]
def decl(order):
    return [(DECL, "".join("    s32 %s;\n" % v for v in order) + "    fps = lbl_80518708[tc->v.rate];\n")]
REPL = {"base": [], "life": prag("opt_lifetimes")}
for nm, o in {"A": "h m s n odd fps fld f", "B": "fld f h m s n odd fps", "C": "h m s n odd fps f fld",
              "D": "f h m s n odd fps fld", "E": "fld h m s n odd fps f"}.items():
    REPL["life_" + nm] = prag("opt_lifetimes") + decl(o.split())
    REPL["d_" + nm] = decl(o.split())
