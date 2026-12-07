SCORE = ["fn_803F4084", "fn_803F83FC"]
exec(open("probes/CRI_sfd_mpv_w57c2c.py").read().split("REPL =")[0])
E1 = """    b->pair[0].p = buf;
    buf += size;
    b->pair[0].len = 0;
    count--;
    b->pair[1].p = buf;"""
E3 = """    b->pair[0].p = buf;
    count--;
    buf += size;
    b->pair[0].len = 0;
    for (i = 0; i < ((count < 16) ? count : 16); i++) {
        b->pair[i + 1].p = buf;
        buf += size;
        b->pair[i + 1].len = 0;
    }"""
E4 = """    b->pair[0].p = buf;
    buf += size;
    b->pair[0].len = 0;
    count--;
    i = 0;
    while (i < ((count < 16) ? count : 16)) {
        b->pair[i + 1].p = buf;
        buf += size;
        b->pair[i + 1].len = 0;
        i++;
    }"""
E5 = """    b->pair[0].p = buf;
    buf += size;
    b->pair[0].len = 0;
    count--;
    for (i = 1; i <= ((count < 16) ? count : 16); i++) {
        b->pair[i].p = buf;
        buf += size;
        b->pair[i].len = 0;
    }"""
REPL = {"E1": [(O, E1)], "E3": [(O, E3)], "E4": [(O, E4)], "E5": [(O, E5)]}
