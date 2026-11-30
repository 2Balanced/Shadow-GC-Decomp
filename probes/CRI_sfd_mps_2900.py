import itertools
NL = chr(10)
A = """    s32 err;
    SfdMpsWork *w;
    SfdMpsPkt pkt;
    s32 n;
    s32 id;
    SfdSj *sj;
    SfdMpsCb fn;
    void *obj;
    s32 type;
    s32 sub;
    s64 pts;
    s32 ok;
    err = 0;
    *used = 0;"""
T = {"err": "s32 err", "w": "SfdMpsWork *w", "pkt": "SfdMpsPkt pkt", "n": "s32 n", "id": "s32 id",
     "sj": "SfdSj *sj", "fn": "SfdMpsCb fn", "obj": "void *obj", "type": "s32 type", "sub": "s32 sub",
     "pts": "s64 pts", "ok": "s32 ok"}
SCORE = ["fn_803F2900"]


def D(names):
    return "".join("    " + T[x] + ";" + NL for x in names) + "    err = 0;" + NL + "    *used = 0;"


REPL = {}
rest = ["pkt", "type", "sub", "pts"]
k = 0
for core in itertools.permutations(["w", "err", "id", "n", "sj"]):
    if core[0] not in ("w", "err"):
        continue
    for tail in (["fn", "obj", "ok"], ["obj", "fn", "ok"], ["ok", "fn", "obj"], ["ok", "obj", "fn"]):
        REPL["v%d" % k] = [(A, D(list(core) + tail + rest))]
        k += 1
