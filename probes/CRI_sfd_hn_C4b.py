exec(open("probes/CRI_sfd_hn_C4a.py").read())
def T(body):
    return [(OLD, """    r = fn_803F9808(hn);
    lbl_805CABA8.f_190[27] = 0;
""" + body + "\n}")]
REPL = {
 "base": [],
 "emptythen": T("""    if (r != 0) {
    } else {
        r = 0;
    }
    return r;"""),
 "emptythen2": T("""    if (r != 0) {
        r = r;
    } else {
        r = 0;
    }
    return r;"""),
 "retelse": T("""    if (r != 0) {
        return r;
    } else {
        r = 0;
    }
    return r;"""),
 "goto2": T("""    if (r == 0) {
        goto zero;
    }
    return r;
zero:
    return 0;"""),
 "goto3": T("""    if (r != 0) {
        goto end;
    } else {
        r = 0;
    }
end:
    return r;"""),
 "gotoret": T("""    if (r != 0) {
        goto end;
    }
    return 0;
end:
    return r;"""),
}
