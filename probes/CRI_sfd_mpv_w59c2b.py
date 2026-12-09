# wave 59 C2: fn_803F5858 - f kept in n (n %= fps), with and without opt_lifetimes off.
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
FB = """    s += n / fps;
    f = n % fps;
    m += s / 60;
    s %= 60;
    h += m / 60;
    m %= 60;
    if (tc->v.drop != 0 && s == 0 && m % 10 != 0 && (f == 0 || f == 1)) {
        f = 2;
    }
"""
FN = """    s += n / fps;
    n %= fps;
    m += s / 60;
    s %= 60;
    h += m / 60;
    m %= 60;
    if (tc->v.drop != 0 && s == 0 && m % 10 != 0 && (n == 0 || n == 1)) {
        n = 2;
    }
"""
ST = "    v->f = f;\n"
def prag(p):
    return [(F0, "#pragma " + p + " off\n" + F0), (F1, "#pragma " + p + " reset\n" + F1)]
def decl(order):
    return [(DECL, "".join("    s32 %s;\n" % v for v in order) + "    fps = lbl_80518708[tc->v.rate];\n")]
NF = [(FB, FN), (ST, "    v->f = n;\n")]
REPL = {"base": [], "nf": NF, "life_nf": prag("opt_lifetimes") + NF}
for nm, o in {"A": "h m s n odd fps fld f", "F": "h m s odd n fps fld f", "G": "m s h n odd fps fld f",
              "H": "fld h m s n odd fps"}.items():
    REPL["life_nf_" + nm] = prag("opt_lifetimes") + decl(o.split()) + NF
    REPL["nf_" + nm] = decl(o.split()) + NF
