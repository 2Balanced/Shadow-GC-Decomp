SCORE = ["fn_803F6DB8"]
_V = open("build/t/v.c").read()
_L = _V.split(chr(10))
_n = [i for i, l in enumerate(_L) if l.startswith("static inline s32 SfdMpvSkipDec")][0]
BODY = chr(10).join(_L[_n + 15:_n + 49]) + chr(10)   # used = ... through 'fn_803F9EDC(...)'
CALL = """            err = SfdMpvSkipDec(hn, sj);
            if (err == 0) {
                *more = 1;
            }
            goto end;
"""
def exp(sjname, pre):
    b = BODY.replace("(sj,", "(" + sjname + ",").replace(", sj)", ", " + sjname + ")")
    b = b.replace("    if (err != 0) {\n        return err;\n    }\n", "    if (err != 0) {\n        goto end;\n    }\n")
    b = b.replace("    return 0;\n", "")
    s = pre + """    { SfdMpvTc *p = &hn->tm.tcC0; src = p++; }
    { SfdMpvTc *p = &hn->tm.tcEC; dst = p++; }
    w = hn->work;
    mpv = w->mpv;
    if (src->x24 < hn->tm.tc118.x24) {
        *dst = *src;
    }
""" + b + "    *more = 1;\n    goto end;\n"
    return "".join(("        " + l if l else l) + chr(10) for l in s.rstrip(chr(10)).split(chr(10)))
D0 = """    s32 err;
    SfdSj *sj;
    SfdSj *s;
    SfdMpvTc *tc;
    SfdMpvWork *w;
"""
VARS = {"a": "    void *mpv;\n    s32 used;\n    s32 r;\n    SfdMpvTc *src;\n    SfdMpvTc *dst;\n",
        "b": "    SfdMpvTc *src;\n    SfdMpvTc *dst;\n    s32 used;\n    s32 r;\n    void *mpv;\n"}
REPL = {}
for vk, vd in VARS.items():
    for pos in range(5):
        dl = D0.split(chr(10))[:-1]
        dl.insert(pos + 1, vd.rstrip(chr(10)))
        d = chr(10).join(dl) + chr(10)
        for sk in ["s", "l"]:
            if sk == "s":
                body = exp("s", "s = sj;\n")
            else:
                body = exp("sl", "")
                body = "            {\n            SfdSj *sl = sj;\n" + body + "            }\n"
            body = body.replace("    res = fn_803D7A90", "    r = fn_803D7A90").replace("switch (res)", "switch (r)")
            REPL["x%s%d%s" % (vk, pos, sk)] = [(CALL, body), (D0, d)]
