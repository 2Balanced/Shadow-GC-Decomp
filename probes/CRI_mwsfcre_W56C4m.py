# Wave 56 (agent C4): mwPlyCreateSofdec with the SFD parameter block as an inline of its own, on
# top of P2 (AttachPicUsrBuf writes the video work through a pointer; opt_lifetimes off).
SCORE = ["mwPlyCreateSofdec", "fn_80404038", "fn_8040629C", "fn_8040543C", "MWSFCRE_DestroySfd",
         "MWSFCRE_ResetSfdHn", "MWSFCRE_SetSupplySj", "mwPlyCalcWorkCprmSfd", "fn_804066B8"]
OLD_APB = """static inline void mwsfcre_AttachPicUsrBuf(MwPly *ply) {
    Sint32 n;
    Sint32 size;
    char *buf;
    MwsfcreUsrBuf *ub = (MwsfcreUsrBuf *)ply->f178;
"""
def apb(order):
    D = {"size": "    Sint32 size;\n", "buf": "    char *buf;\n", "ub": "    MwsfcreUsrBuf *ub;\n"}
    return ("static inline void mwsfcre_AttachPicUsrBuf(MwPly *ply, Sint32 *pn) {\n"
            + "".join(D[x] for x in order) + "    ub = (MwsfcreUsrBuf *)ply->f178;\n")
P2 = [
    ("        n = ply->cprm.nfrm;\n", "        *pn = ply->cprm.nfrm;\n"),
    ("        if (ub->total < (n + 3) * size) {\n", "        if (ub->total < (*pn + 3) * size) {\n"),
    ("            fn_803F83FC(ply->sfd, buf, n + 3, size);\n", "            fn_803F83FC(ply->sfd, buf, *pn + 3, size);\n"),
    ("MwPly *mwPlyCreateSofdec(MwsfdCrePrm *cprm) {\n", "#pragma opt_lifetimes off\nMwPly *mwPlyCreateSofdec(MwsfdCrePrm *cprm) {\n"),
    ("    mwsfcre_AttachPicUsrBuf(ply);\n", "    mwsfcre_AttachPicUsrBuf(ply, &vwk);\n"),
    ("    ply->used = 1;\n    return ply;\n}\n", "    ply->used = 1;\n    return ply;\n}\n#pragma opt_lifetimes reset\n"),
]
BLOCK = """    sfd = ply->sfd;
    a = w->f00C;
    b = w->f008;
    fn_803FC224(sfd, 8, 0);
    fn_803FC224(sfd, 1, 1);
    fn_803FC224(sfd, 0, 0);
    fn_803FC224(sfd, 0x17, 4);
    f = (Float32)(b * a * 1000) + 0.5f;
    t = (Sint32)f;
    if ((Float32)t > f) {
        t--;
    }
    fn_803FC224(sfd, 0x2D, t);
    fn_803FC224(sfd, 0x2C, t);
    fn_803FC224(sfd, 0x2A, t);
    fn_803FC224(sfd, 0xF, 2);
    fn_803FC224(sfd, 0x33, 0);
    fn_803FC224(sfd, 0xE, 0);
    fn_803FC224(sfd, 0x1C, 0);
    fn_803F86B8(sfd, 5, 0);
"""
DECL_OLD = """    Sint32 vwk;
    Sint32 b;
    void *sfd;
    Sint32 a;
    Sint32 i;
    Sint32 t;
    Float32 f;
"""
DD = {"t": "    Sint32 t;\n", "a": "    Sint32 a;\n", "b": "    Sint32 b;\n", "sfd": "    void *sfd;\n",
      "f": "    Float32 f;\n"}
ANCHOR = "static inline Sint32 mwsfcre_VideoWork(MwsfdCrePrm *cprm) {\n"
def inl(order, sig="MwPly *ply, MwsfdWork *w", call="ply, w", tout=False):
    body = "".join(DD[x] for x in order)
    fn = ("static inline void mwsfcre_SfdPara(%s) {\n" % sig) + body + BLOCK + "}\n\n"
    decl = "    Sint32 vwk;\n    Sint32 i;\n" + ("    Sint32 t;\n" if tout else "")
    return [(DECL_OLD, decl), (BLOCK, "    mwsfcre_SfdPara(%s);\n" % call), (ANCHOR, fn + ANCHOR)]
REPL = {}
for ao, an in (("bsu", ("buf", "size", "ub")), ("sbu", ("size", "buf", "ub"))):
    base = [(OLD_APB, apb(an))] + P2
    REPL["P_" + ao] = base
    for nm, order in (("tabsf", "t a b sfd f"), ("absf", "a b sfd t f"), ("fabs_t", "f t a b sfd"),
                      ("tfabs", "t f a b sfd"), ("atbsf", "a t b sfd f")):
        REPL["I_%s_%s" % (ao, nm)] = base + inl(order.split())
# Which parts of P2 the inline still needs.
_I = inl("t a b sfd f".split())
REPL = {"I_bsu_tabsf": REPL["I_bsu_tabsf"],
        "noP2": _I,
        "ptr_noprag": [(OLD_APB, apb(("buf", "size", "ub")))] + P2[:3] + [P2[4]] + _I,
        "prag_noptr": [P2[3], P2[5]] + _I}
