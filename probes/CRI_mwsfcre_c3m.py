NL = chr(10)
src = open("src/CRI/mwsfcre.c").read()
OLD = """    ((MwsfcreUsrBuf *)ply->f160)->buf = usrBuf;
    ((MwsfcreUsrBuf *)ply->f160)->total = 0x800;
    ((MwsfcreUsrBuf *)ply->f160)->size = 0x40;
    ply->f178 = ply->f160;
"""
assert OLD in src
ANCH = "void *fn_8040543C(MwPly *ply, MwsfdCrePrm *cprm) {"
INL = """static inline void mwsfcre_SetUsrBuf(MwsfcreUsrBuf *ub, void *buf, Sint32 total, Sint32 size) {
    ub->buf = buf;
    ub->total = total;
    ub->size = size;
}

"""
REPL = {
 "u1": [(OLD, """    {
        MwsfcreUsrBuf *ub = (MwsfcreUsrBuf *)ply->f160;
        ub->buf = usrBuf;
        ub->total = 0x800;
        ub->size = 0x40;
        ply->f178 = ub;
    }
""")],
 "u2": [(ANCH, INL + ANCH), (OLD, """    mwsfcre_SetUsrBuf((MwsfcreUsrBuf *)ply->f160, usrBuf, 0x800, 0x40);
    ply->f178 = ply->f160;
""")],
 "u3": [(OLD, """    ply->f178 = ply->f160;
    ((MwsfcreUsrBuf *)ply->f178)->buf = usrBuf;
    ((MwsfcreUsrBuf *)ply->f178)->total = 0x800;
    ((MwsfcreUsrBuf *)ply->f178)->size = 0x40;
""")],
 "u4": [(OLD, """    ((MwsfcreUsrBuf *)ply->f160)->buf = usrBuf;
    ((MwsfcreUsrBuf *)ply->f160)->total = 0x800;
    ((MwsfcreUsrBuf *)ply->f160)->size = 0x40;
    ply->f178 = &ply->f160;
""")],
 "u5": [(OLD, """    ply->f178 = ply->f160;
    ((MwsfcreUsrBuf *)ply->f160)->buf = usrBuf;
    ((MwsfcreUsrBuf *)ply->f160)->total = 0x800;
    ((MwsfcreUsrBuf *)ply->f160)->size = 0x40;
""")],
}
SCORE = ["fn_8040543C"]
