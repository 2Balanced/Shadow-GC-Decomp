import itertools
SCORE = ["fn_803F6DB8"]
DOLD = """    SfdMpvWork *w;
    s32 err;
    SfdSj *sj;
    SfdMpvTc *tc;
    SfdSj *s;
"""
names = ["    SfdMpvWork *w;\n", "    s32 err;\n", "    SfdMpvTc *tc;\n", "    SfdSj *s;\n"]
REPL = {}
k = 0
for perm in itertools.permutations(names):
    REPL["o%02d" % k] = [(DOLD, "".join(perm[:2]) + "    SfdSj *sj;\n" + "".join(perm[2:]))]
    k += 1
