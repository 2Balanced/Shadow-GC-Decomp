T = """    mps_InitHn(lbl_805C8CA0->hn, n);
    fn_803D4870();
    fn_803D4B20();
    return 0;
}"""
REPL = {
 "g1": [(T, """    mps_InitHn(lbl_805C8CA0->hn, n);
    goto init;
    return;
init:
    fn_803D4870();
    fn_803D4B20();
    return 0;
}""")],
 "g2": [(T, """    mps_InitHn(lbl_805C8CA0->hn, n);
    goto init;
    return 0;
init:
    fn_803D4870();
    fn_803D4B20();
    return 0;
}""")],
}
SCORE = ["fn_803D4F90"]
