import itertools
SCORE = ["fn_803F4584"]
REPL = {}
OLD = """        mbw = (pic->x00 + 15) / 16 * 16;
        mbh = (pic->x04 + 15) / 16 * 16;
        ypitch = (mbw + 31) / 32 * 32;
        cpitch = (mbw / 2 + 31) / 32 * 32;
        pl->p[0].x0e = ypitch;
        pl->p[0].x0c = cpitch;
        ysize = mbh * ypitch;
        csize = mbh / 2 * cpitch;
"""
MBW = "        mbw = (pic->x00 + 15) / 16 * 16;\n"
MBH = "        mbh = (pic->x04 + 15) / 16 * 16;\n"
YP = "        ypitch = (mbw + 31) / 32 * 32;\n"
CP = "        cpitch = (mbw / 2 + 31) / 32 * 32;\n"
ST = "        pl->p[0].x0e = ypitch;\n        pl->p[0].x0c = cpitch;\n"
SZ = "        ysize = mbh * ypitch;\n        csize = mbh / 2 * cpitch;\n"
V = {
 "a": MBW + YP + CP + MBH + ST + SZ,
 "b": MBW + YP + CP + ST + MBH + SZ,
 "c": MBW + MBH + YP + CP + ST + SZ,
 "d": MBW + YP + CP + MBH + SZ + ST,
 "e": MBH + MBW + YP + CP + ST + SZ,
 "f": MBW + YP + MBH + CP + ST + SZ,
}
for k, v in V.items():
    REPL[k] = [(OLD, v)]
