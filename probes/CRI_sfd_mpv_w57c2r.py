import random
SCORE = ["fn_803F5858", "fn_803F6A70"]
OLD = """static inline void SfdMpvTcNext(SfdMpvTc *tc, SfdMpvTcv *v) {
    s32 fld = tc->v.x1c + tc->v.x1e;
    s32 fps = lbl_80518708[tc->v.rate];
    s32 n;
    s32 odd;
    s32 sec;
    s32 s;
    s32 m;
    s32 h;
    s32 f;
"""
NAMES = ["fld", "fps", "n", "odd", "sec", "s", "m", "h", "f"]
ST = "    fld = tc->v.x1c + tc->v.x1e;\n    fps = lbl_80518708[tc->v.rate];\n"
HEAD = "static inline void SfdMpvTcNext(SfdMpvTc *tc, SfdMpvTcv *v) {\n"
REPL = {"base": []}
REPL["flat"] = [(OLD, HEAD + "".join("    s32 %s;\n" % x for x in NAMES) + ST)]
rng = random.Random(57)
seen = set()
while len(REPL) < 120:
    p = NAMES[:]
    rng.shuffle(p)
    k = "".join(x[0] if x not in ("fps", "fld") else x[:3] for x in p)
    key = tuple(p)
    if key in seen:
        continue
    seen.add(key)
    REPL["r%03d" % len(REPL)] = [(OLD, HEAD + "".join("    s32 %s;\n" % x for x in p) + ST)]
