A = """        tc = &hn->tm.tc68;
        base = &hn->tm.tc3c;
        if (tc->valid == 0) {
            d = 0;
        } else {
            SfdMpvTcNext(tc, &v);"""
SCORE = ["fn_803F6A70"]
REPL = {
    "direct": [(A, """        tc = &hn->tm.tc68;
        base = &hn->tm.tc3c;
        if (hn->tm.tc68.valid == 0) {
            d = 0;
        } else {
            SfdMpvTcNext(&hn->tm.tc68, &v);""")],
    "basefirst": [(A, """        base = &hn->tm.tc3c;
        tc = &hn->tm.tc68;
        if (tc->valid == 0) {
            d = 0;
        } else {
            SfdMpvTcNext(tc, &v);""")],
    "validhn": [(A, """        tc = &hn->tm.tc68;
        base = &hn->tm.tc3c;
        if (hn->tm.tc68.valid == 0) {
            d = 0;
        } else {
            SfdMpvTcNext(tc, &v);""")],
}
