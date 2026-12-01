NL = chr(10)
src = open("src/CRI/mwsfcre.c").read()
OLD = """    prm.fmt = mwsfcre_BufFmt(cprm->bufFmt);
    prm.buf = sfdWk;
    prm.f08 = mwsfcre_wk60;
    prm.f0C = mwsfcre_wk5C;
    prm.f10 = mwsfcre_wk58;
    prm.nfrm = nfrm;
    prm.w = w;
    prm.h = h;
    prm.wk = wk4000;
"""
assert OLD in src
NEW = """    fmt = mwsfcre_BufFmt(cprm->bufFmt);
    prm.buf = sfdWk;
    prm.f08 = mwsfcre_wk60;
    prm.f0C = mwsfcre_wk5C;
    prm.f10 = mwsfcre_wk58;
    prm.nfrm = nfrm;
    prm.w = w;
    prm.h = h;
    prm.fmt = fmt;
    prm.wk = wk4000;
"""
SW = """    switch (cprm->bufFmt) {
    case 0:
        fmt = 3;
        break;
    case 1:
        fmt = 1;
        break;
    case 2:
        fmt = 2;
        break;
    case 3:
        fmt = 3;
        break;
    default:
        fn_804030F8("E206011: MwsfdCrePrm: illigal buffmt.");
        fmt = 3;
        break;
    }
"""
NEW2 = NEW.replace("    fmt = mwsfcre_BufFmt(cprm->bufFmt);" + NL, SW)
DECLS = ["    Sint32 div;" + NL, "    void *sfd;" + NL, "    Sint32 ftype;" + NL, "    Sint32 h;" + NL, "    void *sfdWk;" + NL]
REPL = {}
for k, d in enumerate(DECLS):
    assert d in src, d
    REPL["a%d" % k] = [(OLD, NEW), (d, d + "    Sint32 fmt;" + NL)]
    REPL["b%d" % k] = [(OLD, NEW2), (d, d + "    Sint32 fmt;" + NL)]
SCORE = ["fn_8040543C"]
