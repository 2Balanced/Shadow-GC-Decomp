import itertools
SCORE = ["fn_803F3B80", "fn_803F82D4"]
A = """    s32 r = 0;
    if (hn->work == NULL) {
        r = 0;
    }
    return r;"""
REPL = {}
REPL["b1"] = [(A, """    if (hn->work == NULL) {
        return 0;
    }
    return 0;""")]
REPL["b2"] = [(A, """    s32 r;
    if (hn->work == NULL) {
        r = 0;
    } else {
        r = 0;
    }
    return r;""")]
REPL["b3"] = [(A, """    if (hn->work != NULL) {
    }
    return 0;""")]
REPL["b4"] = [(A, """    s32 r = 0;
    if (hn->work != NULL) {
        return r;
    }
    return r;""")]
D = """    s32 size = 0x204;
    s32 a = 0x80;
    s32 n = 4;
"""
L = {"size": "    s32 size = 0x204;\n", "a": "    s32 a = 0x80;\n", "n": "    s32 n = 4;\n"}
for p in itertools.permutations(L):
    REPL["d_" + "".join(p)] = [(D, "".join(L[k] for k in p))]
REPL["c1"] = [(A, """    hn->work == NULL;
    return 0;""")]
REPL["c2"] = [(A, """    if (hn->work == NULL) {
        ;
    }
    return 0;""")]
REPL["c3"] = [(A, """    s32 r = 0;
    if (hn->work == NULL) {
        return r;
    }
    return r;""")]
REPL["c4"] = [(A, """    s32 r;
    r = (hn->work == NULL) ? 0 : 0;
    return r;""")]
REPL["e1"] = [(A, """    s32 r = 0;
    if (hn->work == NULL) {
        r = r;
    }
    return r;""")]
REPL["e2"] = [(A, """    s32 r = 0;
    if (hn->work == NULL) {
        goto end;
    }
end:
    return r;""")]
REPL["e3"] = [(A, """    s32 r = 0;
    if (hn->work == NULL) {
        return r;
    }
    return 0;""")]
REPL["e4"] = [(A, """    s32 r;
    r = 0;
    if (hn->work == NULL) {
        r = 0;
    }
    return r;""")]
REPL["e5"] = [(A, """    if (hn->work == NULL) {
        return 0;
    } else {
        return 0;
    }""")]
REPL["e6"] = [(A, """    SfdMpvWork *w = hn->work;
    s32 r = 0;
    if (w == NULL) {
        r = 0;
    }
    return r;""")]
REPL["f1"] = [(A, """    s32 r = 0;
    if (hn->work != NULL) {
        r = 0;
    }
    return r;""")]
REPL["f2"] = [(A, """    s32 r;
    r = 0;
    if (hn->work != NULL) {
        r = 0;
    }
    return r;""")]
REPL["f3"] = [(A, """    s32 r = 0;
    if (hn->work) {
        r = 0;
    }
    return r;""")]
