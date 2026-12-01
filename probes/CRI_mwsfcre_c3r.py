import itertools, random
NL = chr(10)
src = open("src/CRI/mwsfcre.c").read()
OLD = """    MwsfdWork *w;
    MwPly *ply;
    Sint32 i;
    void *sfd;
    void *hn;
    Sint32 vwk;
    Sint32 a;
    Sint32 b;
    Sint32 t;
    Float32 f;
    void *sfx;
"""
assert OLD in src
T = {"w": "MwsfdWork *w;", "ply": "MwPly *ply;", "i": "Sint32 i;", "sfd": "void *sfd;", "hn": "void *hn;", "vwk": "Sint32 vwk;", "a": "Sint32 a;", "b": "Sint32 b;", "t": "Sint32 t;", "f": "Float32 f;", "sfx": "void *sfx;"}
names = list(T)
random.seed(7)
REPL = {}
fixed = [
 ["w", "ply", "hn", "vwk", "b", "sfd", "a", "i", "t", "f", "sfx"],
 ["w", "ply", "hn", "vwk", "b", "sfd", "a", "t", "i", "f", "sfx"],
 ["w", "ply", "i", "hn", "vwk", "b", "sfd", "a", "t", "f", "sfx"],
 ["i", "w", "ply", "hn", "vwk", "b", "sfd", "a", "t", "f", "sfx"],
 ["w", "ply", "hn", "vwk", "sfd", "b", "a", "i", "t", "f", "sfx"],
 ["w", "ply", "hn", "vwk", "sfd", "a", "b", "i", "t", "f", "sfx"],
 ["w", "ply", "hn", "vwk", "a", "b", "sfd", "i", "t", "f", "sfx"],
]
for k in range(200):
    p = names[:]
    random.shuffle(p)
    fixed.append(p)
for k, p in enumerate(fixed):
    REPL["r%03d" % k] = [(OLD, "".join("    " + T[x] + NL for x in p))]
SCORE = ["mwPlyCreateSofdec"]
ORDERS = fixed
