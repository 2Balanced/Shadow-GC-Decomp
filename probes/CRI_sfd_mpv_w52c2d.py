import itertools
SCORE = ["fn_803F47F4"]
REPL = {}
OLDB = """        t3 = p1++;
        ti = p0++;
        tc0 = p2++;
"""
ls = ["        t3 = p1++;\n", "        ti = p0++;\n", "        tc0 = p2++;\n"]
for i, p in enumerate(itertools.permutations(ls)):
    REPL["b%d" % i] = [(OLDB, "".join(p))]
OLDD = """        SfdMpvTc *p1 = &hn->tm.tc3c;
        SfdMpvTc *p0 = &hn->tm.tc118;
        SfdMpvTc *p2 = &hn->tm.tcC0;
"""
ds = ["        SfdMpvTc *p1 = &hn->tm.tc3c;\n", "        SfdMpvTc *p0 = &hn->tm.tc118;\n", "        SfdMpvTc *p2 = &hn->tm.tcC0;\n"]
for i, p in enumerate(itertools.permutations(ds)):
    REPL["d%d" % i] = [(OLDD, "".join(p))]
OLDL = """    SfdMpvTc *ti;
    SfdMpvTc *t3;
    SfdMpvTc *tc0;
    SfdMpvTcv tc;
    s32 f;
"""
REPL["l1"] = [(OLDL, "    s32 f;\n    SfdMpvTc *ti;\n    SfdMpvTc *t3;\n    SfdMpvTc *tc0;\n    SfdMpvTcv tc;\n")]
REPL["l2"] = [(OLDL, "    SfdMpvTc *ti;\n    SfdMpvTc *t3;\n    s32 f;\n    SfdMpvTc *tc0;\n    SfdMpvTcv tc;\n")]
REPL["l3"] = [(OLDL, "    SfdMpvTc *tc0;\n    SfdMpvTc *ti;\n    SfdMpvTc *t3;\n    SfdMpvTcv tc;\n    s32 f;\n")]
REPL["l4"] = [(OLDL, "    SfdMpvTc *ti;\n    SfdMpvTc *t3;\n    SfdMpvTcv tc;\n    s32 f;\n    SfdMpvTc *tc0;\n")]
