NL = chr(10)
OLD = """    Sint32 ftype = cprm->ftype;
    Sint32 nfrm = cprm->nfrm;
    Sint32 w = cprm->f08;
    Sint32 h = cprm->f0C;
    Sint32 n = cprm->f14;
    Sint32 rate = cprm->f04;
    void *sfdWk;
    void *mpvWk;
    Sint32 picRet;
    Sint32 bufRet;
    void *adxWk0;
    void *adxWk1;
"""
ASG = "    ftype = cprm->ftype;" + NL + "    nfrm = cprm->nfrm;" + NL + "    w = cprm->f08;" + NL + "    h = cprm->f0C;" + NL + "    n = cprm->f14;" + NL + "    rate = cprm->f04;" + NL
import itertools
REPL = {}
base = ["ftype", "adxWk0", "adxWk1", "nfrm", "w", "h"]
k = 0
for wpos in range(0, 6):
    order = ["ftype", "adxWk0", "adxWk1", "nfrm", "h"]
    order.insert(wpos, "w")
    decl = ""
    for v in order:
        decl += ("    void *%s;" % v if v.startswith("adx") else "    Sint32 %s;" % v) + NL
    decl += "    Sint32 n;" + NL + "    Sint32 rate;" + NL + "    void *sfdWk;" + NL + "    void *mpvWk;" + NL + "    Sint32 picRet;" + NL + "    Sint32 bufRet;" + NL
    REPL["d%d" % k] = [(OLD, decl), ("    Sint32 sizes[3];" + NL, "    Sint32 sizes[3];" + NL + ASG)]
    k += 1
SCORE = ["fn_8040543C"]
