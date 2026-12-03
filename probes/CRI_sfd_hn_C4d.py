exec(open("probes/CRI_sfd_hn_C4c.py").read())
H = """static inline s32 SfdHnRestart(SfdHn *hn) {"""
REPL = {}
REPL["p1"] = [(H, """static inline s32 SfdHnSetBusy(s32 v) {
    lbl_805CABA8.f_190[27] = v;
    return v;
}

""" + H)] + T("""    z = SfdHnSetBusy(0);
    if (r != 0) {
        return r;
    }
    return z;""") + [("""    s32 r;

    hn->f_004C = 0;
    hn->f_0048 = 0;
    lbl_805CABA8.f_190[27] = 1;""", """    s32 r;
    s32 z;

    hn->f_004C = 0;
    hn->f_0048 = 0;
    lbl_805CABA8.f_190[27] = 1;""")]
REPL["p2"] = T("""    if ((lbl_805CABA8.f_190[27] = 0, r) != 0) {
        return r;
    }
    return lbl_805CABA8.f_190[27];""")
REPL["p3"] = T("""    lbl_805CABA8.f_190[27] = 0;
    if (r != 0) {
        return r;
    }
    return lbl_805CABA8.f_190[27];""").copy()
REPL["p3"] = [(a, b.replace("lbl_805CABA8.f_190[27]", "*busy")) for a, b in REPL["p3"]] + [("    lbl_805CABA8.f_190[27] = 1;\n    r = fn_803F9808", "    *busy = 1;\n    r = fn_803F9808"), ("""    s32 r;

    hn->f_004C = 0;
    hn->f_0048 = 0;""", """    s32 r;
    s32 *busy = &lbl_805CABA8.f_190[27];

    hn->f_004C = 0;
    hn->f_0048 = 0;""")]
REPL["p4"] = T("""    lbl_805CABA8.f_190[27] = 0;
    if (r == 0) {
        return lbl_805CABA8.f_190[27];
    }
    return r;""")
REPL["p5"] = T("""    lbl_805CABA8.f_190[27] = 0;
    return r != 0 ? r : lbl_805CABA8.f_190[27];""")
