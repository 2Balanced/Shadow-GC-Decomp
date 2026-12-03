SCORE = ["fn_803F5134"]
REPL = {}
OLD = """    mbw = (pic->x00 + 15) / 16 * 16;
    mbh = (pic->x04 + 15) / 16 * 16;
    pw = (w->prm.x08 + 15) / 16 * 16;
    ph = (w->prm.x0c + 15) / 16 * 16;
    nbuf = w->prm.nbuf;
    ypitch = (mbw + 31) / 32 * 32;
    cpitch = (mbw / 2 + 31) / 32 * 32;
    ysize = mbh * ypitch;
    csize = mbh / 2 * cpitch;
"""
MBW = "    mbw = (pic->x00 + 15) / 16 * 16;\n"
MBH = "    mbh = (pic->x04 + 15) / 16 * 16;\n"
PW = "    pw = (w->prm.x08 + 15) / 16 * 16;\n"
PH = "    ph = (w->prm.x0c + 15) / 16 * 16;\n"
NB = "    nbuf = w->prm.nbuf;\n"
YP = "    ypitch = (mbw + 31) / 32 * 32;\n"
CP = "    cpitch = (mbw / 2 + 31) / 32 * 32;\n"
SZ = "    ysize = mbh * ypitch;\n    csize = mbh / 2 * cpitch;\n"
V = {
 "a": MBW + MBH + YP + CP + PW + PH + NB + SZ,
 "b": MBW + MBH + NB + YP + CP + PW + PH + SZ,
 "c": MBW + MBH + YP + CP + SZ + PW + PH + NB,
 "d": NB + MBW + MBH + YP + CP + PW + PH + SZ,
 "e": MBW + MBH + YP + CP + NB + PW + PH + SZ,
 "f": MBW + YP + CP + MBH + PW + PH + NB + SZ,
}
for k, v in V.items():
    REPL[k] = [(OLD, v)]
    REPL[k + "f"] = [(OLD, v), ("    SfdMpvFrm *fr = w->frm;\n    s32 ypitch;\n", "    SfdMpvFrm *fr;\n    s32 ypitch;\n"), ("    if (fsize * 2 > psize * 2) {", "    fr = w->frm;\n    if (fsize * 2 > psize * 2) {")]
