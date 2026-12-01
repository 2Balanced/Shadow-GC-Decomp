import itertools
NL = chr(10)
src = open("src/CRI/mwsfcre.c").read()
a = src.index("static inline Sint32 mwsfcre_HasAudio(")
b = src.index(NL + "}" + NL, a) + 3
OLD = src[a:b]
A = {"Ar": "    case 2:" + NL + "    case 3:" + NL + "        return 0;"}
C4 = {
 "c4r": "    case 4:" + NL + "        return 1;",
 "c4b": "    case 4:" + NL + "        break;",
 "c4": "    case 4:",
}
D = {
 "dr": "    default:" + NL + "        return 1;",
 "db": "    default:" + NL + "        break;",
 "dx": None,
}
W = {}
k = 0
for ak, av in A.items():
    for ck, cv in C4.items():
        for dk, dv in D.items():
            blocks = [x for x in (av, cv, dv) if x]
            for order in itertools.permutations(blocks):
                for tail in ("    return 1;", ""):
                    body = "    switch (ftype) {" + NL + NL.join(order) + NL + "    }" + NL + tail
                    W["g%03d" % k] = "static inline Sint32 mwsfcre_HasAudio(Sint32 ftype) {" + NL + body + NL + "}" + NL
                    k += 1
REPL = {kk: [(OLD, v)] for kk, v in W.items()}
SCORE = ["fn_8040543C"]
