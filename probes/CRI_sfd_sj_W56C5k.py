"""fn_803EFE5C: the cut forms at optimization levels 1-4 (wave 56, C5)."""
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
 "rp": """    p = cprm->buf;
    buf[0] = p;
    for (i = 0; i < 7; i++) {
        p += cprm->size[i];
        buf[i + 1] = p;
    }
""",
 "rp8": """    p = cprm->buf;
    for (i = 0; i < 8; i++) {
        buf[i] = p;
        p += cprm->size[i];
    }
""",
 "ch": """    p = cprm->buf;
    buf[0] = p;
    p += cprm->size[0];
    buf[1] = p;
    p += cprm->size[1];
    buf[2] = p;
    p += cprm->size[2];
    buf[3] = p;
    p += cprm->size[3];
    buf[4] = p;
    p += cprm->size[4];
    buf[5] = p;
    p += cprm->size[5];
    buf[6] = p;
    p += cprm->size[6];
    buf[7] = p;
""",
}
REPL = {}
for ck, c in CUTS.items():
    for lv in ("1", "2", "3", "4"):
        fn = FN.replace(LOOP, c)
        if ck in ("rp", "rp8", "ch"):
            fn = fn.replace("    u8 *buf[8];\n", "    u8 *buf[8];\n    u8 *p;\n")
        if lv != "4":
            fn = "#pragma optimization_level %s\n%s#pragma optimization_level reset\n" % (lv, fn)
        REPL["%s_L%s" % (ck, lv)] = [(FN, fn)]
