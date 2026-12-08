SCORE = ["fn_803F6A70", "fn_803F5858"]
DECL = """    s32 m;
    s32 fld;
    s32 n;
    s32 s;
    s32 h;
    s32 odd;
    s32 fps;
    s32 f;
"""
D2 = """    s32 h;
    s32 m;
    s32 s;
    s32 n;
    s32 odd;
    s32 fps;
    s32 fld;
    s32 f;
"""
NST = """    n = tc->v.tref + 1;
    n = tc->v.f + n;
    n += fld / 2;
"""
FORMS = {"P1": "    n = (tc->v.f + tc->v.tref + 1) + fld / 2;\n",
         "P2": "    n = fld / 2 + (tc->v.f + tc->v.tref + 1);\n",
         "P3": "    n = tc->v.f + (tc->v.tref + 1) + fld / 2;\n",
         "P4": "    n = tc->v.tref + 1 + tc->v.f + fld / 2;\n",
         "P5": "    n = (tc->v.f + (tc->v.tref + 1)) + fld / 2;\n",
         "P7": "    n = tc->v.f + tc->v.tref + (fld / 2 + 1);\n",
         "P8": "    n = tc->v.f + 1 + tc->v.tref + fld / 2;\n"}
REPL = {"base": []}
for k, f in FORMS.items():
    REPL[k + "2"] = [(NST, f), (DECL, D2)]
