import random
SCORE = ["fn_803F5134"]
ST = {
 "MBW": "    mbw = (pic->x00 + 15) / 16 * 16;\n",
 "MBH": "    mbh = (pic->x04 + 15) / 16 * 16;\n",
 "PW": "    pw = (w->prm.x08 + 15) / 16 * 16;\n",
 "PH": "    ph = (w->prm.x0c + 15) / 16 * 16;\n",
 "NB": "    nbuf = w->prm.nbuf;\n",
 "YP": "    ypitch = (mbw + 31) / 32 * 32;\n",
 "CP": "    cpitch = (mbw / 2 + 31) / 32 * 32;\n",
 "YS": "    ysize = mbh * ypitch;\n",
 "CS": "    csize = mbh / 2 * cpitch;\n",
 "FS": "    fsize = ysize + csize * 2 + 0x20;\n",
 "PS": "    psize = ph * ((pw + 31) / 32 * 32) + ph / 2 * ((pw / 2 + 31) / 32 * 32) * 2 + 0x20;\n",
 "FR": "    fr = w->frm;\n",
}
DEP = {"YP": ["MBW"], "CP": ["MBW"], "YS": ["MBH", "YP"], "CS": ["MBH", "CP"], "FS": ["YS", "CS"], "PS": ["PW", "PH"]}
ORDER = ["MBW", "MBH", "PW", "PH", "NB", "YP", "CP", "YS", "CS", "FS", "PS"]
OLD = "".join(ST[k] for k in ORDER)
FRD = "    SfdMpvFrm *fr = w->frm;\n"
def topo(rng, items):
    left = list(items)
    out = []
    while left:
        ready = [x for x in left if all(d in out for d in DEP.get(x, []))]
        x = rng.choice(ready)
        out.append(x)
        left.remove(x)
    return out
REPL = {"base": []}
rng = random.Random(11)
seen = set()
k = 0
while k < 500:
    o = topo(rng, ORDER + (["FR"] if k % 2 else []))
    t = tuple(o)
    if t in seen:
        continue
    seen.add(t)
    r = [(OLD, "".join(ST[x] for x in o))]
    if "FR" in o:
        r.append((FRD, "    SfdMpvFrm *fr;\n"))
    REPL["o%d" % k] = r
    k += 1
