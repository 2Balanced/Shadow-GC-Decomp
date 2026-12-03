SCORE = ["fn_803F6DB8"]
OLD = """    *more = 0;
    w = hn->work;
    hn->x978 = 0;
    if (w->x078 != 0xCC || w->x170 == 0) {
        code &= 0xCC;
    }
    if ((err = fn_803EF390(hn, hn->x1FC8, (void **)&sj)) != 0) {"""
ANCH = "static inline void SfdMpvSetEnd(SfdMpvHn *hn, s32 sj) {\n"
INL = """static inline s32 SfdMpvStartX(SfdMpvHn *hn, SfdMpvWork *w, s32 *code, s32 n, SfdSj **sj) {
    hn->x978 = 0;
    if (w->x078 != 0xCC || w->x170 == 0) {
        *code &= 0xCC;
    }
    return fn_803EF390(hn, n, (void **)sj);
}

static inline s32 SfdMpvGetSjX(SfdMpvHn *hn, SfdMpvWork *w, s32 code, s32 n, SfdSj **sj) {
    return fn_803EF390(hn, n, (void **)sj);
}

"""
V = {
    "n1": ("""    *more = 0;
    w = hn->work;
    n = hn->x1FC8;
    hn->x978 = 0;
    if (w->x078 != 0xCC || w->x170 == 0) {
        code &= 0xCC;
    }
    if ((err = fn_803EF390(hn, n, (void **)&sj)) != 0) {""", True),
    "n2": ("""    *more = 0;
    {
        s32 n;
        w = hn->work;
        n = hn->x1FC8;
        hn->x978 = 0;
        if (w->x078 != 0xCC || w->x170 == 0) {
            code &= 0xCC;
        }
        err = fn_803EF390(hn, n, (void **)&sj);
    }
    if (err != 0) {""", False),
}
REPL = {}
for k, (v, decl) in V.items():
    r = [(OLD, v)]
    if decl:
        r.append(("    s32 res;\n    *more = 0;", "    s32 res;\n    s32 n;\n    *more = 0;"))
    REPL[k] = r
