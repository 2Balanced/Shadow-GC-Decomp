SCORE = ["fn_803F9BF0", "fn_803F9D5C"]
OLD = """    r = SfdHnHalt(hn);
    if (r != 0) {
        return r;
    }
    return SfdHnRestart(hn);
}"""
REPL = {
 "flat": [(OLD, """    r = SfdHnHalt(hn);
    if (r != 0) {
        return r;
    }
    hn->f_004C = 0;
    hn->f_0048 = 0;
    lbl_805CABA8.f_190[27] = 1;
    r = fn_803F9808(hn);
    lbl_805CABA8.f_190[27] = 0;
    if (r != 0) {
        return r;
    }
    return 0;
}""")],
 "flat2": [(OLD, """    r = SfdHnHalt(hn);
    if (r != 0) {
        return r;
    }
    hn->f_004C = 0;
    hn->f_0048 = 0;
    lbl_805CABA8.f_190[27] = 1;
    r = fn_803F9808(hn);
    lbl_805CABA8.f_190[27] = 0;
    if (r != 0) {
        return r;
    }
    return lbl_805CABA8.f_190[27];
}""")],
}
