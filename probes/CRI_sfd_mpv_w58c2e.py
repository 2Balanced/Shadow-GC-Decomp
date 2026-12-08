import itertools, random
SCORE = ["fn_803F5134"]
OLD = """    s32 ypitch;
    s32 cpitch;
    s32 ysize;
    s32 csize;
    s32 fsize;
    s32 psize;
    s32 n;
    s32 nbuf;
    s32 off;
    s32 total;
    s32 i;
    s32 m;
    s32 mbw;
    s32 mbh;
    s32 pw;
    s32 ph;
    u8 *base;
"""
def decl(names):
    return "".join("    %s %s;\n" % ("u8 *" if n == "base" else "s32", n) if n != "base" else "    u8 *base;\n" for n in names)
HEAD = ["base", "fsize", "ypitch", "cpitch", "ysize", "csize", "nbuf", "n"]
TAIL = ["psize", "total", "off", "i", "m", "mbw", "mbh", "pw", "ph"]
REPL = {"base": []}
REPL["h0"] = [(OLD, decl(HEAD + TAIL))]
random.seed(1)
perms = list(itertools.permutations(TAIL))
random.shuffle(perms)
for k, p in enumerate(perms[:60]):
    REPL["t%d" % k] = [(OLD, decl(HEAD + list(p)))]
