import itertools, os
NL = chr(10)
src = open("src/CRI/mwsfcre.c").read()
WHICH = os.environ.get("BR", "else")
REPL = {}
if WHICH == "else":
    D = ["        Sint32 fmt = cprm->bufFmt;", "        Sint32 pn = cprm->nfrm;", "        Sint32 pw = cprm->f08;", "        Sint32 ph = cprm->f0C;", "        Sint32 size;"]
    old = NL.join(D) + NL
    assert old in src
    names = ["fmt", "pn", "pw", "ph", "size"]
    for k, p in enumerate(itertools.permutations(range(5))):
        decl = "".join("        Sint32 %s;" % names[j] + NL for j in p)
        asg = "        fmt = cprm->bufFmt;" + NL + "        pn = cprm->nfrm;" + NL + "        pw = cprm->f08;" + NL + "        ph = cprm->f0C;" + NL
        REPL["e%03d" % k] = [(old, decl + asg)]
else:
    D = ["    Sint32 ret = 0;", "    Sint32 fmt = cprm->bufFmt;", "    Sint32 nfrm = cprm->nfrm;", "    Sint32 w = cprm->f08;", "    Sint32 h = cprm->f0C;", "    Sint32 size;", "    Sint32 i;"]
    old = NL.join(D) + NL
    assert old in src
    names = ["ret", "fmt", "nfrm", "w", "h", "size", "i"]
    for k, p in enumerate(itertools.permutations(range(1, 7))):
        decl = "".join("    Sint32 %s;" % names[j] + NL for j in [0] + list(p))
        asg = "    ret = 0;" + NL + "    fmt = cprm->bufFmt;" + NL + "    nfrm = cprm->nfrm;" + NL + "    w = cprm->f08;" + NL + "    h = cprm->f0C;" + NL
        REPL["f%03d" % k] = [(old, decl + asg)]
SCORE = ["fn_8040543C"]
