exec(open("probes/CRI_sfd_hn_C4a.py").read())
def T(body, decl=""):
    return [(OLD, """    r = fn_803F9808(hn);
""" + body + "\n}")]
REPL = {
 "z1": T("""    lbl_805CABA8.f_190[27] = 0;
    if (r != 0) {
        return r;
    }
    return lbl_805CABA8.f_190[27];"""),
 "z2": T("""    lbl_805CABA8.f_190[27] = z;
    if (r != 0) {
        return r;
    }
    return z;""", "    s32 z = 0;\n"),
 "z3": T("""    lbl_805CABA8.f_190[27] = z = 0;
    if (r != 0) {
        return r;
    }
    return z;""", "    s32 z;\n"),
 "z4": T("""    lbl_805CABA8.f_190[27] = 0;
    if (r == 0) {
        r = 0;
    } else {
        return r;
    }
    return r;"""),
 "z5": T("""    lbl_805CABA8.f_190[27] = 0;
    if (r) {
        return r;
    }
    return r;"""),
 "z6": T("""    lbl_805CABA8.f_190[27] = 0;
    return r;"""),
}
def T2(body, decl):
    return [("""static inline s32 SfdHnRestart(SfdHn *hn) {
    s32 r;
""", """static inline s32 SfdHnRestart(SfdHn *hn) {
    s32 r;
""" + decl)] + T(body)
REPL = {"z1": REPL["z1"]}
REPL["z2"] = T2("""    lbl_805CABA8.f_190[27] = z;
    if (r != 0) {
        return r;
    }
    return z;""", "    s32 z = 0;\n")
REPL["z1b"] = T("""    lbl_805CABA8.f_190[27] = 0;
    if (r != 0) {
        goto end;
    }
    r = lbl_805CABA8.f_190[27];
end:
    return r;""")
REPL["z1c"] = T("""    lbl_805CABA8.f_190[27] = 0;
    if (r == 0) {
        r = lbl_805CABA8.f_190[27];
    }
    return r;""")
