"""fn_803EFE5C: size reloads, the cut through a pointer, pointer analysis (wave 56, C5)."""
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
SCORE = ["fn_803EFE5C"]
FH = "s32 fn_803EFE5C(SfdSjHn *hn, SfdTrnEnt *ent, SfdSjBufCprm *cprm) {"
i0 = OLD.index(FH)
FN = OLD[i0:OLD.index("\n}\n", i0) + 3]
LOOP = """    buf[0] = cprm->buf;
    for (i = 0; i < 7; i++) {
        buf[i + 1] = buf[i] + cprm->size[i];
    }
"""
assert LOOP in FN
CUTS = {
 "loop": LOOP,
 "cut": "    SfdSjCut(buf, cprm);\n",
 "pl": """    pb = buf;
    pb[0] = cprm->buf;
    for (i = 0; i < 7; i++) {
        pb[i + 1] = pb[i] + cprm->size[i];
    }
""",
}
SIZE = {
 "v": [],
 "R": [("    SfdSjSetSlotEnt(&ent[3], hn, buf[3], cprm->size[3]);\n    SfdSjSetBufEnt(&ent[4], buf[4], cprm->size[4]);\n    SfdSjSetSlotEnt(&ent[5], hn, buf[5], cprm->size[5]);\n    SfdSjSetBufEnt(&ent[6], buf[6], cprm->size[6]);\n",
        "    SfdSjSetSlotEnt(&ent[3], hn, buf[3], &cprm->size[3]);\n    SfdSjSetBufEnt(&ent[4], buf[4], &cprm->size[4]);\n    SfdSjSetSlotEnt(&ent[5], hn, buf[5], &cprm->size[5]);\n    SfdSjSetBufEnt(&ent[6], buf[6], &cprm->size[6]);\n")],
}
HR = [
 ("static inline void SfdSjSetSlotEnt(SfdTrnEnt *ent, SfdSjHn *hn, u8 *buf, s32 size) {\n    SfdTrnBuf *p = (SfdTrnBuf *)&ent->io;\n    s32 i;\n    SfdSjEntHead(ent, 1, size != 0);\n    p->buf = buf;\n    p->size = size;",
  "static inline void SfdSjSetSlotEnt(SfdTrnEnt *ent, SfdSjHn *hn, u8 *buf, s32 *size) {\n    SfdTrnBuf *p = (SfdTrnBuf *)&ent->io;\n    s32 i;\n    SfdSjEntHead(ent, 1, *size != 0);\n    p->buf = buf;\n    p->size = *size;"),
 ("static inline void SfdSjSetBufEnt(SfdTrnEnt *ent, u8 *buf, s32 size) {\n    SfdTrnBuf *p = (SfdTrnBuf *)&ent->io;\n    SfdSjEntHead(ent, 2, size != 0);\n    p->buf = buf;\n    p->size = size;",
  "static inline void SfdSjSetBufEnt(SfdTrnEnt *ent, u8 *buf, s32 *size) {\n    SfdTrnBuf *p = (SfdTrnBuf *)&ent->io;\n    SfdSjEntHead(ent, 2, *size != 0);\n    p->buf = buf;\n    p->size = *size;"),
]
for a, b in HR:
    assert a in OLD, a[:60]
REPL = {}
for ck, c in CUTS.items():
    for sk, s in SIZE.items():
        for pk in ("", "P"):
            fn = FN.replace(LOOP, c)
            if ck == "pl":
                fn = fn.replace("    u8 *buf[8];\n", "    u8 *buf[8];\n    u8 **pb;\n")
            for a, b in s:
                fn = fn.replace(a, b)
            if pk:
                fn = "#pragma opt_pointer_analysis off\n" + fn + "#pragma opt_pointer_analysis reset\n"
            r = [(FN, fn)]
            if sk == "R":
                r = HR + r
            REPL["%s_%s%s" % (ck, sk, pk)] = r
