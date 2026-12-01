NL = chr(10)
src = open("src/CRI/mwsfcre.c").read()
CALL = "    vwk = mwsfcre_VideoWork(cprm);" + NL
assert CALL in src
DECL = "    void *sfx;" + NL
DIRECT = """    n = cprm->f14;
    ftype = cprm->ftype;
    rate = cprm->f04;
    if (n <= 0) {
        n = 1;
    }
    if (ftype == 2) {
        vwk = n * (rate / 8 / 2048 * 2048);
    } else if (ftype == 3) {
        vwk = n * (rate / 8 / 2048 * 2048);
    } else {
        vwk = n * (rate / 8 / 2048 * 2048);
    }
"""
import itertools
REPL = {}
k = 0
for p in itertools.permutations(["n", "ftype", "rate"]):
    REPL["v%d" % k] = [(CALL, DIRECT), (DECL, DECL + "".join("    Sint32 %s;" % x + NL for x in p))]
    k += 1
REPL["c1"] = [(CALL, "    vwk = (Sint32)mwsfcre_VideoWork(cprm);" + NL)]
SCORE = ["mwPlyCreateSofdec"]
