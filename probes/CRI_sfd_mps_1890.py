A = """    w = hn->work;
    fn_803F0FB4(hn);
    if ((err = SfdMpsSetHdr(hn, w, info)) != 0) {
        return err;
    }"""
SCORE = ["fn_803F1890"]
B = """    w = hn->work;
    fn_803F0FB4(hn);
    hdr = &info->hdr;
    mps = w->mps;
    e1 = fn_803D46EC(mps, hdr->sys, hdr->syslen, &used, &flags);
    e2 = fn_803D46EC(mps, hdr->psm, hdr->psmlen, &used, &flags);
    if (e1 != 0 || e2 != 0) {
        err = fn_803F1478(hn, 0xFF000D0D);
    } else {
        err = 0;
    }
    if (err != 0) {
        return err;
    }"""
DECL0 = """    SfdMpsInfo *info;
    SfdMpsWork *w;
    s32 err;
"""
T = {"info": "SfdMpsInfo *info", "hdr": "SfdMpsHdr *hdr", "mps": "void *mps", "w": "SfdMpsWork *w",
     "err": "s32 err", "e1": "s32 e1", "e2": "s32 e2", "used": "s32 used", "flags": "s32 flags"}
NL = chr(10)


def D(*names):
    return "".join("    " + T[n] + ";" + NL for n in names)


DECLS = {
    "d": D("info", "hdr", "mps", "w", "err", "e1", "e2", "used", "flags"),
    "e": D("info", "hdr", "mps", "w", "e1", "e2", "used", "flags", "err"),
    "f": D("e1", "info", "hdr", "mps", "w", "e2", "used", "flags", "err"),
    "g": D("info", "hdr", "mps", "w", "e1", "e2", "flags", "used", "err"),
}
REPL = {}
for k, d in DECLS.items():
    REPL["fn_" + k] = [(DECL0 + "    info = SfdMpsFrmInfo(hn);", d + "    info = SfdMpsFrmInfo(hn);"), (A, B)]
