SCORE = ["fn_803F4084", "fn_803F83FC"]
O = """    b->pair[0].p = buf;
    p = buf + size;
    b->pair[0].len = 0;
    count--;
    for (i = 0; i < ((count < 16) ? count : 16); i++) {
        b->pair[i + 1].p = p;
        p += size;
        b->pair[i + 1].len = 0;
    }"""
A = """    b->pair[0].p = buf;
    buf += size;
    b->pair[0].len = 0;
    count--;
    for (i = 0; i < ((count < 16) ? count : 16); i++) {
        b->pair[i + 1].p = buf;
        buf += size;
        b->pair[i + 1].len = 0;
    }"""
A2 = """    b->pair[0].p = buf;
    buf += size;
    b->pair[0].len = 0;
    count--;
    p = buf;
    for (i = 0; i < ((count < 16) ? count : 16); i++) {
        b->pair[i + 1].p = p;
        p += size;
        b->pair[i + 1].len = 0;
    }"""
A3 = """    b->pair[0].p = buf;
    buf += size;
    b->pair[0].len = 0;
    count--;
    for (i = 0; i < ((count < 16) ? count : 16); i++) {
        b->pair[i + 1].p = buf;
        b->pair[i + 1].len = 0;
        buf += size;
    }"""
REPL = {"base": [], "A": [(O, A)], "A2": [(O, A2)], "A3": [(O, A3)]}
