import itertools
SCORE = ["fn_803F4584"]
OLD0 = """        pl->p[0] = w->rec[w->x138];
        pl->p[1] = w->rec[w->x13C];
"""
NEW0 = """        {
            SfdMpvPlane *r = w->rec;
            pl->p[0] = r[w->x138];
            pl->p[1] = r[w->x13C];
        }
"""
OLD = """        mbw = (pic->x00 + 15) / 16 * 16;
        mbh = (pic->x04 + 15) / 16 * 16;
        ypitch = (mbw + 31) / 32 * 32;
        cpitch = (mbw / 2 + 31) / 32 * 32;
        pl->p[0].x0e = ypitch;
        pl->p[0].x0c = cpitch;
        ysize = mbh * ypitch;
        csize = mbh / 2 * cpitch;
"""
S = {
    "w": "        mbw = (pic->x00 + 15) / 16 * 16;\n",
    "h": "        mbh = (pic->x04 + 15) / 16 * 16;\n",
    "y": "        ypitch = (mbw + 31) / 32 * 32;\n",
    "c": "        cpitch = (mbw / 2 + 31) / 32 * 32;\n",
    "Y": "        pl->p[0].x0e = ypitch;\n",
    "C": "        pl->p[0].x0c = cpitch;\n",
    "s": "        ysize = mbh * ypitch;\n",
    "t": "        csize = mbh / 2 * cpitch;\n",
}
orders = ["whycYCst", "wycYChst", "wycYhCst", "wyYcChst", "wycYCh st".replace(" ", ""), "wycYChts", "wyYchCst", "wycYhst C".replace(" ", "")]
REPL = {}
for o in orders:
    if sorted(o) != sorted("whycYCst"):
        continue
    REPL[o] = [(OLD0, NEW0), (OLD, "".join(S[c] for c in o))]
