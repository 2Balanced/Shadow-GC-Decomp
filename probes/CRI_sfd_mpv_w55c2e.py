SCORE = ["fn_803F4084", "fn_803F83FC"]
O = """    b->pair[0].p = buf;
    p = buf + size;
    b->pair[0].len = 0;"""
V = {
 "N": """    p = (b->pair[0].p = buf) + size;
    b->pair[0].len = 0;""",
 "O2": """    b->pair[0].p = buf;
    p = &buf[size];
    b->pair[0].len = 0;""",
 "P": """    b->pair[0].p = buf;
    p = size + buf;
    b->pair[0].len = 0;""",
 "Q": """    p = buf;
    b->pair[0].p = p;
    p = p + size;
    b->pair[0].len = 0;""",
 "R": """    b->pair[0].p = p = buf;
    b->pair[0].len = 0;
    p += size;""",
 "S": """    b->pair[0].p = buf;
    b->pair[0].len = 0;
    p = buf;
    p += size;""",
 "T": """    *(u8 **)&b->pair[0] = buf;
    p = buf + size;
    b->pair[0].len = 0;""",
}
REPL = {k: [(O, v)] for k, v in V.items()}
