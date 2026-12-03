# Wave 50 (agent C3): fn_80404038's handle must be coloured ahead of the pool base.
NL = chr(10)
_S = open("src/CRI/mwsfcre.c", encoding="utf-8").read()
_a = _S.index("Sint32 fn_80404038(MwPly *ply) {")
_b = _S.index("/* Uncalled stand-in that the linker drops: it pools mwPlyCreateSofdec")
F = _S[_a:_b]
REPL = {}
def v(name, new, extra=None):
    REPL[name] = [(F, new)] + (extra or [])
v("ftvar", F.replace("    void *p = mwsfcre_Malloc(ply, size);", "    void *p = mwsfcre_Malloc(ply, size);" + NL + "    Sint32 ft;").replace("    if (fn_804039A0(cprm) == 1) {", "    ft = fn_804039A0(cprm);" + NL + "    if (ft == 1) {"))
v("q", F.replace("        p = mwsfcre_Malloc(ply, 0x20000);", "        void *q;" + NL + "        q = mwsfcre_Malloc(ply, 0x20000);").replace("        if (p == NULL) {" + NL + "            fn_804030F8(\"E2053004", "        if (q == NULL) {" + NL + "            fn_804030F8(\"E2053004").replace("        ply->f180 = p;", "        ply->f180 = q;"))
body = F[F.index("{") + 1:]
inl_ply = "static inline Sint32 mwsfcre_AllocSfx(MwPly *ply) {" + body + NL + "Sint32 fn_80404038(MwPly *ply) {" + NL + "    return mwsfcre_AllocSfx(ply);" + NL + "}" + NL + NL
inl_hn = "static inline Sint32 mwsfcre_AllocSfx(void *hn) {" + NL + "    MwPly *ply = hn;" + body + NL + "Sint32 fn_80404038(MwPly *ply) {" + NL + "    return mwsfcre_AllocSfx(ply);" + NL + "}" + NL + NL
v("inl_ply", inl_ply)
v("inl_hn", inl_hn)
v("loc", F.replace("Sint32 fn_80404038(MwPly *ply) {" + NL, "Sint32 fn_80404038(MwPly *hn) {" + NL + "    MwPly *ply = hn;" + NL))
v("sizefirst", F.replace("    MwsfdCrePrm *cprm = &ply->cprm;" + NL + "    Sint32 size = fn_80403E44(ply->cprm.f08, ply->cprm.f0C);" + NL,
                         "    Sint32 size = fn_80403E44(ply->cprm.f08, ply->cprm.f0C);" + NL + "    MwsfdCrePrm *cprm = &ply->cprm;" + NL))
v("cprmuse", F.replace("fn_80403E44(ply->cprm.f08, ply->cprm.f0C)", "fn_80403E44(cprm->f08, cprm->f0C)"))
SCORE = ["fn_80404038"]
