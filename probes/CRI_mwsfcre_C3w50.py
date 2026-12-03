# Wave 50 (agent C3): SetFrmBufs' frame-size block is rescheduled after allocation because the
# copy of mwsfcre_FrmSize's result into 'size' is deleted; make 'size' the inline's result.
_S = open("src/CRI/mwsfcre.c", encoding="utf-8").read()
_a = _S.index("static inline Sint32 mwsfcre_SetFrmBufs(")
_b = _S.index("static inline Sint32 mwsfcre_HasAudio(")
_F = _S[_a:_b]
NL = chr(10)
CALL = "    size = mwsfcre_FrmSize(w, h);" + NL
_s = _F.index(CALL)
_e = _F.index("    return ret;" + NL + "}")
_body = _F[_s + len(CALL):_e]
_ind = "".join(("    " + l if l else l) + NL for l in _body.split(NL)[:-1])
_nb = "    {" + NL + "        Sint32 size = mwsfcre_FrmSize(w, h);" + NL + _ind + "    }" + NL
_F2 = _F[:_s] + _nb + _F[_e:]
REPL = {}
REPL["block"] = [(_F, _F2.replace("    Sint32 size;" + NL, ""))]
REPL["block_keepdecl"] = [(_F, _F2)]
SCORE = ["fn_8040543C"]
EXP = ("    w16 = (w + 15) / 16 * 16;" + NL + "    h16 = (h + 15) / 16 * 16;" + NL +
       "    size = h16 * ((w16 + 31) / 32 * 32) + (h16 / 2) * ((w16 / 2 + 31) / 32 * 32) * 2 + 0x20;" + NL)
for nm, decl in (("exp_hw", "    Sint32 h16;" + NL + "    Sint32 w16;" + NL),
                 ("exp_wh", "    Sint32 w16;" + NL + "    Sint32 h16;" + NL)):
    for pos in ("top", "afterSize", "end"):
        F3 = _F.replace(CALL, EXP)
        if pos == "top":
            F3 = F3.replace("    void **p;" + NL, decl + "    void **p;" + NL, 1)
        elif pos == "afterSize":
            F3 = F3.replace("    Sint32 size;" + NL, "    Sint32 size;" + NL + decl, 1)
        else:
            F3 = F3.replace("    Sint32 i;" + NL, "    Sint32 i;" + NL + decl, 1)
        REPL[nm + "_" + pos] = [(_F, F3)]
REPL = {}
_decls = ["    void **p;", "    Sint32 ret = 0;", "    Sint32 fmt = cprm->bufFmt;", "    Sint32 nfrm = cprm->nfrm;",
          "    Sint32 w = cprm->f08;", "    Sint32 h = cprm->f0C;", "    Sint32 size;", "    Sint32 i;"]
_dtxt = NL.join(_decls) + NL
assert _dtxt in _F
for nm, pair in (("hw", ["    Sint32 h16;", "    Sint32 w16;"]), ("wh", ["    Sint32 w16;", "    Sint32 h16;"])):
    for k in range(len(_decls) + 1):
        d = _decls[:k] + pair + _decls[k:]
        F3 = _F.replace(CALL, EXP).replace(_dtxt, NL.join(d) + NL)
        REPL["e%s%d" % (nm, k)] = [(_F, F3)]
    # nested block around the computation
    F3 = _F.replace(CALL, "    {" + NL + NL.join("    " + x for x in pair) + NL + "".join("    " + l + NL for l in EXP.split(NL)[:-1]) + "    }" + NL)
    REPL["nest_" + nm] = [(_F, F3)]
REPL = {}
_FS_OLD = """static inline Sint32 mwsfcre_FrmSize(Sint32 w, Sint32 h) {
    Sint32 h16;
    Sint32 w16;
    w16 = (w + 15) / 16 * 16;
    h16 = (h + 15) / 16 * 16;
    return h16 * ((w16 + 31) / 32 * 32) + (h16 / 2) * ((w16 / 2 + 31) / 32 * 32) * 2 + 0x20;
}
"""
assert _FS_OLD in _S
_H = "((h + 15) / 16 * 16)"
_W = "((w + 15) / 16 * 16)"
_ONE = "    return %s * ((%s + 31) / 32 * 32) + (%s / 2) * ((%s / 2 + 31) / 32 * 32) * 2 + 0x20;" % (_H, _W, _H, _W)
_FS1 = "static inline Sint32 mwsfcre_FrmSize1(Sint32 w, Sint32 h) {" + NL + _ONE + NL + "}" + NL
REPL["one_global"] = [(_FS_OLD, _FS_OLD.split("{")[0] + "{" + NL + _ONE + NL + "}" + NL)]
REPL["one_local"] = [(_FS_OLD, _FS_OLD + NL + _FS1), (_F, _F.replace("mwsfcre_FrmSize(w, h)", "mwsfcre_FrmSize1(w, h)"))]
# inner helpers returning w16/h16
_FS2 = ("static inline Sint32 mwsfcre_Al16(Sint32 v) {" + NL + "    return (v + 15) / 16 * 16;" + NL + "}" + NL + NL +
        "static inline Sint32 mwsfcre_FrmSize2(Sint32 w16, Sint32 h16) {" + NL +
        "    return h16 * ((w16 + 31) / 32 * 32) + (h16 / 2) * ((w16 / 2 + 31) / 32 * 32) * 2 + 0x20;" + NL + "}" + NL)
REPL["two_local_wh"] = [(_FS_OLD, _FS_OLD + NL + _FS2), (_F, _F.replace("mwsfcre_FrmSize(w, h)", "mwsfcre_FrmSize2(mwsfcre_Al16(w), mwsfcre_Al16(h))"))]
REPL = {}
_G = _F.replace(CALL, "").replace("    Sint32 size;" + NL, "")
_G1 = _G.replace("mwsfcre_usrBufSize < size", "mwsfcre_usrBufSize < mwsfcre_FrmSize(w, h)").replace("mwsfcre_Malloc(ply, size)", "mwsfcre_Malloc(ply, mwsfcre_FrmSize(w, h))")
REPL["nosize"] = [(_F, _G1)]
# size as the inline's result through a const local
REPL["constsize"] = [(_F, _F.replace("    Sint32 size;" + NL, "").replace(CALL, "    {" + NL + "    const Sint32 size = mwsfcre_FrmSize(w, h);" + NL).replace("    return ret;" + NL + "}", "    }" + NL + "    return ret;" + NL + "}"))]
