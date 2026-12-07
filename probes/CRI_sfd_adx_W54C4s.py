SCORE = ["fn_803EDD18"]
import itertools
O = "    work->adxt = adxt;\n    hn->cb = &hn->cbtab;\n    work->sj = sj;\n"
O1 = "    work->adxt = adxt;\n    work->sj = sj;\n    hn->cb = &hn->cbtab;\n"
D = ["    SfdAdxWork *work;\n", "    void *adxt;\n", "    SfdSj *sj;\n", "    s32 err;\n"]
OLD = "s32 fn_803EDD18(SfdAdxHn *hn) {\n" + "".join(D)
REPL = {"base": []}
for p in itertools.permutations(range(4)):
    new = "s32 fn_803EDD18(SfdAdxHn *hn) {\n" + "".join(D[i] for i in p)
    REPL["p" + "".join(map(str, p))] = [(OLD, new)]
    REPL["q" + "".join(map(str, p))] = [(OLD, new), (O, O1)]
