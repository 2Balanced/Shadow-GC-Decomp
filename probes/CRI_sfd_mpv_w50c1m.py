SCORE = ["fn_803F5858"]
REPL = {}
OLD = """    s32 fld = tc->v.x1c + tc->v.x1e;
    s32 fps = lbl_80518708[tc->v.rate];
    s32 n = tc->v.f + (tc->v.tref + 1) + fld / 2;
    s32 sec = n / fps;
    s32 s = tc->v.s + sec;
    s32 m = tc->v.m + s / 60;
    s32 h;
    s32 f;
    s = s % 60;
    h = tc->v.h + m / 60;
    m = m % 60;
    f = n - sec * fps;
    if (tc->v.drop != 0 && s == 0 && m % 10 != 0 && (f == 0 || f == 1)) {
        f = 2;
    }
    v->rate = tc->v.rate;
    v->drop = tc->v.drop;
    v->h = h;
    v->m = m;
    v->s = s;
    v->f = f;
    v->x1e = fld % 2;
}"""
REPL["base"] = [(OLD, OLD)]
A = """    s32 fld = tc->v.x1c + tc->v.x1e;
    s32 fps = lbl_80518708[tc->v.rate];
    s32 n = tc->v.f + (tc->v.tref + 1) + fld / 2;
    s32 odd = fld % 2;
    s32 sec = n / fps;
    s32 s = tc->v.s + sec;
    s32 m = tc->v.m + s / 60;
    s32 h;
    s32 f;
    s = s % 60;
    h = tc->v.h + m / 60;
    m = m % 60;
    f = n - sec * fps;
    if (tc->v.drop != 0 && s == 0 && m % 10 != 0 && (f == 0 || f == 1)) {
        f = 2;
    }
    v->rate = tc->v.rate;
    v->drop = tc->v.drop;
    v->h = h;
    v->m = m;
    v->s = s;
    v->f = f;
    v->x1e = odd;
}"""
REPL["odd"] = [(OLD, A)]
B = A.replace("""    s32 sec = n / fps;
    s32 s = tc->v.s + sec;
    s32 m = tc->v.m + s / 60;
    s32 h;
    s32 f;
    s = s % 60;
    h = tc->v.h + m / 60;
    m = m % 60;
    f = n - sec * fps;""", """    s32 s;
    s32 m;
    s32 h;
    s32 f;
    s = n / fps;
    f = n % fps;
    s += tc->v.s;
    m = tc->v.m + s / 60;
    s = s % 60;
    h = tc->v.h + m / 60;
    m = m % 60;""")
REPL["odd_q4"] = [(OLD, B)]
NN = "    s32 n = tc->v.f + (tc->v.tref + 1) + fld / 2;\n"
for k, v in {"n1": "    s32 n = tc->v.f + tc->v.tref + 1 + fld / 2;\n", "n2": "    s32 n = fld / 2 + (tc->v.f + tc->v.tref + 1);\n", "n3": "    s32 n = (tc->v.tref + 1) + tc->v.f + fld / 2;\n", "n4": "    s32 n = tc->v.tref + 1 + tc->v.f + fld / 2;\n", "n5": "    s32 n = tc->v.f + (tc->v.tref + 1 + fld / 2);\n"}.items():
    REPL["odd_" + k] = [(OLD, A.replace(NN, v))]
