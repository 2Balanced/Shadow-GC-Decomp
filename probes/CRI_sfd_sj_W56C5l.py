"""fn_803EFE5C at optimization level 3: the entry 1/2 buffer loads (wave 56, C5)."""
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_803EFE5C"]
FH = "s32 fn_803EFE5C(SfdSjHn *hn, SfdTrnEnt *ent, SfdSjBufCprm *cprm) {"
i0 = OLD.index(FH)
FN = OLD[i0:OLD.index("\n}\n", i0) + 3]
RP8 = """    for (i = 0; i < 8; i++) {
        buf[i] = p;
        p += cprm->size[i];
    }
"""
RP7 = """    for (i = 0; i < 7; i++) {
        buf[i] = p;
        p += cprm->size[i];
    }
    buf[7] = p;
"""
assert RP8 in FN
SJ0 = "static inline s32 SfdSjSetSjEnt(SfdTrnEnt *ent, u8 *buf, s32 size, s32 rest) {\n"
assert SJ0 in OLD
CR = "        err = SfdSjCreate(&cprm, buf, size, rest);\n"
assert CR in OLD
SL = [("static inline void SfdSjSetSlotEnt(SfdTrnEnt *ent, SfdSjHn *hn, u8 *buf, s32 *size) {\n    SfdTrnBuf *p = (SfdTrnBuf *)&ent->io;\n    s32 i;\n    SfdSjEntHead(ent, 1, *size != 0);\n    p->buf = buf;\n    p->size = *size;",
       "static inline void SfdSjSetSlotEnt(SfdTrnEnt *ent, SfdSjHn *hn, u8 *buf, s32 size) {\n    SfdTrnBuf *p = (SfdTrnBuf *)&ent->io;\n    s32 i;\n    SfdSjEntHead(ent, 1, size != 0);\n    p->buf = buf;\n    p->size = size;"),
      ("static inline void SfdSjSetBufEnt(SfdTrnEnt *ent, u8 *buf, s32 *size) {\n    SfdTrnBuf *p = (SfdTrnBuf *)&ent->io;\n    SfdSjEntHead(ent, 2, *size != 0);\n    p->buf = buf;\n    p->size = *size;",
       "static inline void SfdSjSetBufEnt(SfdTrnEnt *ent, u8 *buf, s32 size) {\n    SfdTrnBuf *p = (SfdTrnBuf *)&ent->io;\n    SfdSjEntHead(ent, 2, size != 0);\n    p->buf = buf;\n    p->size = size;")]
for a, b in SL:
    assert a in OLD
REPL = {}
for lk, lp in (("8", RP8), ("7", RP7)):
    for sk in ("R", "v"):
        for bk in ("b", "P", "O"):
            fn = FN.replace(RP8, lp)
            r = []
            if sk == "v":
                r += SL
                for k in range(3, 7):
                    fn = fn.replace("&cprm->size[%d]" % k, "cprm->size[%d]" % k)
            if bk == "P":
                r += [(SJ0, SJ0.replace("u8 *buf,", "u8 **buf,")), (CR, CR.replace("buf,", "*buf,"))]
                for k in range(3):
                    fn = fn.replace("&ent[%d], buf[%d]," % (k, k), "&ent[%d], &buf[%d]," % (k, k))
            if bk == "O":
                r += [(SJ0, SJ0.replace("u8 *buf, s32 size,", "s32 size, u8 *buf,"))]
                for k in range(3):
                    fn = fn.replace("&ent[%d], buf[%d], cprm->size[%d]," % (k, k, k), "&ent[%d], cprm->size[%d], buf[%d]," % (k, k, k))
            r.append((FN, fn))
            REPL["rp%s_%s_%s" % (lk, sk, bk)] = r
