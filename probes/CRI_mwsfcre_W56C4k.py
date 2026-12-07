SCORE = ["mwPlyCreateSofdec"]
OLDA = """static inline void mwsfcre_AttachPicUsrBuf(MwPly *ply) {
    Sint32 n;
    Sint32 size;
    char *buf;
    MwsfcreUsrBuf *ub = (MwsfcreUsrBuf *)ply->f178;
    if (ub == NULL) {
        fn_804030F8("E02120501: Internal Error: mwsfcre_AttachPicUsrBuf().");
    } else {
        n = ply->cprm.nfrm;
        size = ub->size;
        buf = ub->buf;
        if (ub->total < (n + 3) * size) {
            fn_804030F8("E02120502: mwsfcre_AttachPicUsrBuf(): usrdatbuf is short.");
        } else if (fn_80406B80() == 1) {
            fn_803F83FC(ply->sfd, buf, n + 3, size);
        }
    }
}"""
NEWA = OLDA.replace("mwsfcre_AttachPicUsrBuf(MwPly *ply) {\n    Sint32 n;\n", "mwsfcre_AttachPicUsrBuf(MwPly *ply, Sint32 *pn) {\n").replace("        n = ply->cprm.nfrm;", "        *pn = ply->cprm.nfrm;").replace("(n + 3) * size", "(*pn + 3) * size").replace("buf, n + 3, size", "buf, *pn + 3, size")
CALL = "    mwsfcre_AttachPicUsrBuf(ply);\n"
F = "MwPly *mwPlyCreateSofdec(MwsfdCrePrm *cprm) {"
FEND = """    ply->used = 1;
    return ply;
}
"""
PRAG = [(F, "#pragma opt_lifetimes off\n" + F), (FEND, FEND + "#pragma opt_lifetimes reset\n")]
PTR = [(OLDA, NEWA), (CALL, "    mwsfcre_AttachPicUsrBuf(ply, &vwk);\n")]
INPLACE = [(CALL, """    {
        Sint32 size;
        char *buf;
        MwsfcreUsrBuf *ub = (MwsfcreUsrBuf *)ply->f178;
        if (ub == NULL) {
            fn_804030F8("E02120501: Internal Error: mwsfcre_AttachPicUsrBuf().");
        } else {
            vwk = ply->cprm.nfrm;
            size = ub->size;
            buf = ub->buf;
            if (ub->total < (vwk + 3) * size) {
                fn_804030F8("E02120502: mwsfcre_AttachPicUsrBuf(): usrdatbuf is short.");
            } else if (fn_80406B80() == 1) {
                fn_803F83FC(ply->sfd, buf, vwk + 3, size);
            }
        }
    }
""")]
REPL = {"base": [], "P1": PTR, "P2": PTR + PRAG, "P3": PRAG, "P4": INPLACE + PRAG, "P5": INPLACE}
