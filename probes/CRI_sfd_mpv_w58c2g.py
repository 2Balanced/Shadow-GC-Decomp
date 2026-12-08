import itertools, random
SCORE = ["fn_803F5134"]
OLD = """    u8 *base;
    s32 off;
    s32 fsize;
    s32 cpitch;
    s32 ypitch;
    s32 ysize;
    s32 csize;
    s32 nbuf;
    s32 i;
    s32 n;
    s32 psize;
    s32 total;
    s32 m;
    s32 mbw;
    s32 mbh;
    s32 pw;
    s32 ph;
"""
def decl(names):
    return "".join(("    u8 *base;\n" if n == "base" else "    s32 %s;\n" % n) for n in names)
HEAD = ["base", "fsize", "ypitch", "cpitch", "ysize", "csize"]
TAIL = ["nbuf", "n", "i", "psize", "total", "off", "m", "mbw", "mbh", "pw", "ph"]
REPL = {"base": []}
random.seed(7)
seen = set()
k = 0
while k < 300:
    p = TAIL[:]
    random.shuffle(p)
    t = tuple(p)
    if t in seen:
        continue
    seen.add(t)
    REPL["g%d" % k] = [(OLD, decl(HEAD + p))]
    k += 1
