SCORE = ["fn_803FCCB4", "fn_803FCB28"]
OLD = """    *t = tc->m * 3600000 + (tc->h * 216000000 + tc->s * 60000 + (tc->f + tc->f_18) * 1000 +
                            tc->half * 500);"""
OLDB = """    *t = (tc->f + (tc->h * 215892 + (tc->m * 3598 + tc->m / 10 * 2 + tc->s * 60) + tc->f_18)) * 1000 +
         tc->half * 500;"""
REPL = {
 "seq": [(OLD, """    s32 v;
    v = tc->h * 216000000;
    v += tc->s * 60000;
    v += (tc->f + tc->f_18) * 1000;
    v += tc->half * 500;
    *t = tc->m * 3600000 + v;""")],
 "tmp": [(OLD, """    s32 v = tc->h * 216000000 + tc->s * 60000 + (tc->f + tc->f_18) * 1000 + tc->half * 500;
    *t = tc->m * 3600000 + v;""")],
 "ms": [(OLD, """    *t = tc->m * 3600000 + (tc->h * 216000000 + tc->s * 60000 + (tc->f + tc->f_18) * 1000 +
                            tc->half * 500);""".replace("tc->h * 216000000", "tc->h * (s32)216000000"))],
 "u": [(OLD, OLD.replace("216000000", "216000000U").replace("3600000", "3600000U"))],
 "bseq": [(OLDB, """    s32 fr;
    fr = tc->m * 3598 + tc->m / 10 * 2 + tc->s * 60;
    fr = tc->h * 215892 + fr;
    fr += tc->f_18;
    *t = (tc->f + fr) * 1000 + tc->half * 500;""")],
 "btmp": [(OLDB, """    s32 fr = tc->m * 3598 + tc->m / 10 * 2 + tc->s * 60;
    *t = (tc->f + (tc->h * 215892 + fr + tc->f_18)) * 1000 + tc->half * 500;""")],
}
