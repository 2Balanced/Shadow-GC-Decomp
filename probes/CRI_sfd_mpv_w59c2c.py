# wave 59 C2: fn_803F6A70 with f kept in n (n %= fps): decl orders, opt_lifetimes off.
import itertools
SCORE = ["fn_803F6A70", "fn_803F5858"]
F0 = "void fn_803F5858(SfdMpvHn *hn, SfdMpvPic *pic, s64 t, s32 on) {"
F1 = "void fn_803F567C(s64 t, s32 rate, s32 drop, s32 bias, SfdMpvTcv *tc) {"
G0 = "s32 fn_803F6A70(SfdMpvHn *hn, SfdSj *sj) {"
G1 = "static inline s32 SfdMpvTcOut(SfdMpvHn *hn, s32 nw) {"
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
FN = FB.replace("f = n % fps;", "n %= fps;").replace("(f == 0 || f == 1)", "(n == 0 || n == 1)").replace("f = 2;", "n = 2;")
ST = "    v->f = f;\n"
NF = [(FB, FN), (ST, "    v->f = n;\n")]
def prag(a, b, p):
    return [(a, "#pragma " + p + " off\n" + a), (b, "#pragma " + p + " reset\n" + b)]
def decl(order):
    return [(DECL, "".join("    s32 %s;\n" % v for v in order) + "    fps = lbl_80518708[tc->v.rate];\n")]
REPL = {}
vs = ["m", "fld", "n", "s", "h", "odd", "fps"]
for i, o in enumerate(itertools.permutations(["m", "s", "h"])):
    for j, o2 in enumerate([["fld", "n", "odd", "fps"], ["n", "odd", "fps", "fld"], ["fld", "fps", "odd", "n"]]):
        order = list(o) + o2
        REPL["d%d%d" % (i, j)] = NF + decl(order)
        REPL["L%d%d" % (i, j)] = NF + decl(order) + prag(G0, G1, "opt_lifetimes")
REPL["nf"] = NF
REPL["nfL"] = NF + prag(G0, G1, "opt_lifetimes")
