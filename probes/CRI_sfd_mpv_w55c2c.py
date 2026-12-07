SCORE = ["fn_803F4084", "fn_803F83FC"]
O = """    b->pair[0].p = buf;
    p = buf + size;
    b->pair[0].len = 0;"""
REPL = {
 "E": [(O, """    b->pair[0].p = buf;
    p = b->pair[0].p + size;
    b->pair[0].len = 0;""")],
 "F": [(O, """    b->pair[0].p = buf;
    p = b->buf + size;
    b->pair[0].len = 0;""")],
 "G": [(O, """    b->pair[0].p = buf;
    p = buf + b->size;
    b->pair[0].len = 0;""")],
 "H": [(O, """    b->pair[0].p = buf;
    p = b->pair[0].p + b->size;
    b->pair[0].len = 0;""")],
 "I": [(O, """    b->pair[0].p = buf;
    b->pair[0].len = 0;
    p = b->pair[0].p + size;""")],
}
