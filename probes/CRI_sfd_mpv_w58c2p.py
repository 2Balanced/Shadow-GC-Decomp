SCORE = ["fn_803F6A70", "fn_803F5858"]
OLD = """    n = tc->v.tref + 1;
    n = tc->v.f + n;
    n += fld / 2;
    odd = fld % 2;
    sec = n / fps;
    s = tc->v.s + sec;
    m = tc->v.m + s / 60;
    s = s % 60;
    h = tc->v.h + m / 60;
    m = m % 60;
    f = n - sec * fps;
"""
N = """    n = tc->v.tref + 1;
    n = tc->v.f + n;
    n += fld / 2;
    odd = fld % 2;
"""
REPL = {"base": []}
REPL["x1"] = [(OLD, "    h = tc->v.h;\n    m = tc->v.m;\n    s = tc->v.s;\n" + N + "    sec = n / fps;\n    s += sec;\n    m += s / 60;\n    s %= 60;\n    h += m / 60;\n    m %= 60;\n    f = n - sec * fps;\n")]
REPL["x2"] = [(OLD, N + "    h = tc->v.h;\n    m = tc->v.m;\n    s = tc->v.s;\n    sec = n / fps;\n    s += sec;\n    m += s / 60;\n    s %= 60;\n    h += m / 60;\n    m %= 60;\n    f = n - sec * fps;\n")]
REPL["x3"] = [(OLD, N + "    sec = n / fps;\n    s = tc->v.s;\n    m = tc->v.m;\n    h = tc->v.h;\n    s += sec;\n    m += s / 60;\n    s %= 60;\n    h += m / 60;\n    m %= 60;\n    f = n - sec * fps;\n")]
REPL["x4"] = [(OLD, N + "    s = tc->v.s;\n    m = tc->v.m;\n    h = tc->v.h;\n    s += n / fps;\n    f = n % fps;\n    m += s / 60;\n    s %= 60;\n    h += m / 60;\n    m %= 60;\n")]
REPL["x5"] = [(OLD, "    h = tc->v.h;\n    m = tc->v.m;\n    s = tc->v.s;\n" + N + "    s += n / fps;\n    f = n % fps;\n    m += s / 60;\n    s %= 60;\n    h += m / 60;\n    m %= 60;\n")]
REPL["x6"] = [(OLD, N + "    sec = n / fps;\n    f = n - sec * fps;\n    s = tc->v.s + sec;\n    m = tc->v.m + s / 60;\n    s = s % 60;\n    h = tc->v.h + m / 60;\n    m = m % 60;\n")]
REPL["x7"] = [(OLD, "    n = tc->v.tref + 1;\n    n = tc->v.f + n;\n    n += fld / 2;\n    odd = fld % 2;\n    sec = n / fps;\n    f = n % fps;\n    s = tc->v.s + sec;\n    m = tc->v.m + s / 60;\n    s = s % 60;\n    h = tc->v.h + m / 60;\n    m = m % 60;\n")]
