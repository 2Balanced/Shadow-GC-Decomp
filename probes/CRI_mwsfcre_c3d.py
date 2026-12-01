NL = chr(10)
src = open("src/CRI/mwsfcre.c").read()
a = src.index("MwsfcreSfdPrm lbl_80569D20[3] = {")
b = src.index("};", a) + 3
rows = src[a:b].split(NL)[1:4]
T3 = "".join("MwsfcreSfdPrm %s = %s;" % (n, r.strip().rstrip(",")) + NL for n, r in zip(["lbl_80569D20", "lbl_80569D64", "lbl_80569DA8"], rows))
TBL = [(src[a:b], T3), ("prm = lbl_80569D20[0];", "prm = lbl_80569D20;"), ("prm = lbl_80569D20[1];", "prm = lbl_80569D64;"), ("prm = lbl_80569D20[2];", "prm = lbl_80569DA8;")]
m0 = src.index("    lbl_80569DEC.pitch =")
m1 = src.index("    switch (ftype) {", m0)
MPV_OLD = src[m0:m1]
INL = """static inline void mwsfcre_SetMpvPrm(MwsfcreMpvPrm *mp, MwsfdCrePrm *cprm, Sint32 nfrm) {
    Sint32 w = cprm->f08;
    Sint32 h = cprm->f0C;
    mp->pitch = (w / 2 + 31) / 32 * 32;
    mp->h2 = h / 2;
    mp->w = w;
    mp->h = h;
    mp->f10 = 0;
    mp->w2 = w;
    mp->h3 = h;
    mp->nfrm = nfrm;
    mp->f20 = 0;
}

static inline void mwsfcre_SetAdxPrm(MwsfcreAdxPrm *ap, void *wk0, void *wk1) {
    ap->wk0 = wk0;
    ap->wk1 = wk1;
}

"""
ANCH = "void *fn_8040543C(MwPly *ply, MwsfdCrePrm *cprm) {"
MPV1 = [(ANCH, INL + ANCH), (MPV_OLD, "    mwsfcre_SetMpvPrm(&lbl_80569DEC, cprm, nfrm);" + NL + "    mwsfcre_SetAdxPrm(&lbl_80569E10, adxWk0, adxWk1);" + NL)]
REPL = {"t1": TBL, "m1": MPV1, "tm1": TBL + MPV1}
SCORE = ["fn_8040543C"]
