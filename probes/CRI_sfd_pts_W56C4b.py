SCORE = ["fn_803FBE08"]
OLD = """void fn_803FBE08(SfdHn *hn) {
    if (hn->tinfo == NULL) {
        return;
    }
    fn_803FBB88(hn);
    TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);
}"""
def body(s):
    return [(OLD, "void fn_803FBE08(SfdHn *hn) {\n" + s + "}")]
REPL = {"base": []}
REPL["inc1"] = body("""    s32 *p;
    SfdTimeInfo *ti;
    if (hn->tinfo == NULL) {
        return;
    }
    fn_803FBB88(hn);
    p = (s32 *)&hn->tinfo;
    ti = (SfdTimeInfo *)*p++;
    TimeInfoUpdate(hn, ti, p);
""")
REPL["inc2"] = body("""    SfdTimeInfo **p;
    SfdTimeInfo *ti;
    if (hn->tinfo == NULL) {
        return;
    }
    fn_803FBB88(hn);
    p = &hn->tinfo;
    ti = *p++;
    TimeInfoUpdate(hn, ti, (s32 *)p);
""")
REPL["inc3"] = body("""    s32 *p;
    if (hn->tinfo == NULL) {
        return;
    }
    fn_803FBB88(hn);
    p = (s32 *)&hn->tinfo;
    p++;
    TimeInfoUpdate(hn, hn->tinfo, p);
""")
REPL["inc4"] = body("""    s32 *p;
    if (hn->tinfo == NULL) {
        return;
    }
    fn_803FBB88(hn);
    p = (s32 *)&hn->tinfo;
    TimeInfoUpdate(hn, hn->tinfo, ++p);
""")
REPL["inc5"] = body("""    s32 *p = (s32 *)&hn->tinfo;
    SfdTimeInfo *ti;
    if (*p == 0) {
        return;
    }
    fn_803FBB88(hn);
    ti = (SfdTimeInfo *)*p++;
    TimeInfoUpdate(hn, ti, p);
""")
REPL["inc6"] = body("""    s32 *p = (s32 *)&hn->tinfo;
    if (*p++ == 0) {
        return;
    }
    fn_803FBB88(hn);
    TimeInfoUpdate(hn, hn->tinfo, p);
""")
REPL["inc7"] = body("""    s32 *p;
    SfdTimeInfo *ti;
    if (hn->tinfo == NULL) {
        return;
    }
    fn_803FBB88(hn);
    p = (s32 *)&hn->tinfo;
    ti = (SfdTimeInfo *)p[0];
    p += 1;
    TimeInfoUpdate(hn, ti, p);
""")
