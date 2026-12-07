T = """    mps_InitHn(lbl_805C8CA0->hn, n);
    fn_803D4870();"""
I = "mps_InitHn(lbl_805C8CA0->hn, n);"
def v(body): return [(T, body + "\n    fn_803D4870();")]
REPL = {
 "dw": v("    do { %s break; } while (0);" % I),
 "ff": v("    for (;;) { %s break; }" % I),
 "sw": v("    switch (n) { default: %s break; }" % I),
 "sw2": v("    switch (n) { default: %s break; case 0x7FFFFFFF: return; }" % I),
 "sw3": v("    switch (n) { default: %s break; case 0: break; }" % I),
 "wl": v("    while (1) { %s goto L; }\nL:" % I),
 "ff2": v("    for (;;) { %s break; return; }" % I),
 "dw2": v("    do { %s break; return; } while (0);" % I),
 "sw4": v("    switch (0) { case 0: %s break; return; }" % I),
}
SCORE = ["fn_803D4F90"]
