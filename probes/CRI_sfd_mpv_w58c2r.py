SCORE = ["fn_803F6A70", "fn_803F5858"]
DECL = """    s32 m;
    s32 fld;
    s32 n;
    s32 s;
    s32 h;
    s32 odd;
    s32 fps;
    s32 f;
    fps = lbl_80518708[tc->v.rate];
    fld = tc->v.x1c + tc->v.x1e;
"""
NST = """    n = tc->v.tref + 1;
    n = tc->v.f + n;
    n += fld / 2;
"""
REPL = {"base": []}
D2 = """    s32 h;
    s32 m;
    s32 s;
    s32 n;
    s32 odd;
    s32 fps;
    s32 fld;
    s32 f;
    fps = lbl_80518708[tc->v.rate];
    fld = tc->v.x1c + tc->v.x1e;
"""
D3 = """    s32 h;
    s32 m;
    s32 s;
    s32 fld;
    s32 n;
    s32 odd;
    s32 fps;
    s32 f;
    fps = lbl_80518708[tc->v.rate];
    fld = tc->v.x1c + tc->v.x1e;
"""
D4 = """    s32 f;
    s32 h;
    s32 m;
    s32 s;
    s32 n;
    s32 odd;
    s32 fps;
    s32 fld;
    fps = lbl_80518708[tc->v.rate];
    fld = tc->v.x1c + tc->v.x1e;
"""
FORMS = {"A": "    n = tc->v.f + tc->v.tref + 1 + fld / 2;\n",
         "C": "    n = tc->v.f + (tc->v.tref + 1) + fld / 2;\n",
         "B": "    n = tc->v.tref + 1;\n    n += tc->v.f + fld / 2;\n"}
for k, f in FORMS.items():
    REPL[k] = [(NST, f)]
    REPL[k + "2"] = [(NST, f), (DECL, D2)]
    REPL[k + "3"] = [(NST, f), (DECL, D3)]
    REPL[k + "4"] = [(NST, f), (DECL, D4)]
REPL["N2"] = [(DECL, D2)]
