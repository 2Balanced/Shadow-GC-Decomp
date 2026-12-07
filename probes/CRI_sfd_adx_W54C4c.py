SCORE = ["fn_803EE504"]
S0 = """    err = fn_803EF8B8(hn, hn->x200c, &info);
    if (err != 0) {
        return err;
    }
    *len = info.c1.len;
    work->read(hn, info.c1.data, info.c1.len, &n);
"""
REPL = {"base": []}
DE = ("    s32 ret;\n    err = fn_803EF8B8", "    s32 ret;\n    u8 *data;\n    s32 l;\n    err = fn_803EF8B8")
DE2 = ("    s32 ret;\n    err = fn_803EF8B8", "    s32 ret;\n    s32 l;\n    u8 *data;\n    err = fn_803EF8B8")
B1 = """    err = fn_803EF8B8(hn, hn->x200c, &info);
    data = info.c1.data;
    l = info.c1.len;
    if (err != 0) {
        return err;
    }
    *len = l;
    work->read(hn, data, l, &n);
"""
B2 = B1.replace("    data = info.c1.data;\n    l = info.c1.len;\n", "    l = info.c1.len;\n    data = info.c1.data;\n")
B3 = """    err = fn_803EF8B8(hn, hn->x200c, &info);
    l = info.c1.len;
    if (err != 0) {
        return err;
    }
    *len = l;
    work->read(hn, info.c1.data, l, &n);
"""
B4 = """    err = fn_803EF8B8(hn, hn->x200c, &info);
    *len = info.c1.len;
    if (err != 0) {
        return err;
    }
    work->read(hn, info.c1.data, *len, &n);
"""
for n, b in [("b1", B1), ("b2", B2), ("b3", B3)]:
    for dn, de in [("", DE), ("d", DE2)]:
        REPL[n + dn] = [(S0, b), de]
REPL["b4"] = [(S0, B4)]
