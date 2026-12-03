SCORE = ["fn_803F5858", "fn_803F6A70"]
REPL = {}
OLD = """    s32 fld = tc->v.x1c + tc->v.x1e;
    s32 fps = lbl_80518708[tc->v.rate];
    s32 n = tc->v.f + tc->v.tref + 1 + fld / 2;
    s32 odd = fld % 2;
    s32 sec = n / fps;
    s32 s = tc->v.s + sec;
    s32 m = tc->v.m + s / 60;
    s32 h;
    s32 f;
"""
HEAD = """    s32 fld = tc->v.x1c + tc->v.x1e;
    s32 fps = lbl_80518708[tc->v.rate];
    s32 n;
    s32 odd;
    s32 sec;
    s32 s;
    s32 m;
    s32 h;
    s32 f;
"""
TAILS = """    sec = n / fps;
    s = tc->v.s + sec;
    m = tc->v.m + s / 60;
"""
NS = {
 "n1": "    n = tc->v.f + (tc->v.tref + 1);\n    n += fld / 2;\n",
 "n2": "    n = tc->v.tref + 1;\n    n += tc->v.f;\n    n += fld / 2;\n",
 "n3": "    n = tc->v.tref + 1;\n    n = tc->v.f + n;\n    n += fld / 2;\n",
 "n4": "    n = tc->v.f + (tc->v.tref + 1);\n    n = n + fld / 2;\n",
}
for k, nv in NS.items():
    for o, ov in {"a": "    odd = fld % 2;\n", "b": ""}.items():
        body = HEAD + nv + ov + TAILS
        rep = [(OLD, body)]
        if o == "b":
            rep.append(("    v->x1e = odd;\n", "    v->x1e = fld % 2;\n"))
        REPL[k + o] = rep
        body2 = HEAD + ov + nv + TAILS
        REPL[k + o + "x"] = [(OLD, body2)] + rep[1:]
