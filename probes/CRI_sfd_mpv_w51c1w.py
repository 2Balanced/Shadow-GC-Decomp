import itertools
SCORE = ["fn_803F47F4"]
OLD = "        fr->x040 = pl.x28 + (a + w->x174);\n"
E = {
    "e1": "        fr->x040 = (a + w->x174) + pl.x28;\n",
    "e2": "        fr->x040 = pl.x28 + a + w->x174;\n",
    "e3": "        fr->x040 = a + w->x174 + pl.x28;\n",
    "e4": "        fr->x040 = a + (w->x174 + pl.x28);\n",
    "e5": "        fr->x040 = (w->x174 + a) + pl.x28;\n",
    "e6": "        fr->x040 = pl.x28 + (w->x174 + a);\n",
    "e7": "        fr->x040 = w->x174 + a + pl.x28;\n",
    "e8": "        fr->x040 = pl.x28 + w->x174 + a;\n",
    "e9": "        fr->x040 = w->x174 + (a + pl.x28);\n",
}
DOLD = """    SfdMpvWork *w = hn->work;
    SfdMpvPic *pic = &w->pic;
    void *mpv = w->mpv;
"""
D = {
    "d0": DOLD,
    "d1": """    SfdMpvWork *w = hn->work;
    void *mpv = w->mpv;
    SfdMpvPic *pic = &w->pic;
""",
}
REPL = {}
for (en, e), (dn, d) in itertools.product(E.items(), D.items()):
    REPL[en + dn] = [(OLD, e), (DOLD, d)]
