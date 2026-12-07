T = """    mps_InitHn(lbl_805C8CA0->hn, n);
    fn_803D4870();
    fn_803D4B20();
    return 0;
}"""
REPL = {
 "base": [],
 "v1": [(T, """    if (n > 0) {
        mps_InitHn(lbl_805C8CA0->hn, n);
        fn_803D4870();
        fn_803D4B20();
        return 0;
    }
    fn_803D4870();
    fn_803D4B20();
    return 0;
}""")],
 "v2": [(T, """    if (n > 0) {
        mps_InitHn(lbl_805C8CA0->hn, n);
    } else {
        fn_803D4870();
        fn_803D4B20();
        return 0;
    }
    fn_803D4870();
    fn_803D4B20();
    return 0;
}""")],
 "v3": [(T, """    if (n <= 0) {
        fn_803D4870();
        fn_803D4B20();
        return 0;
    }
    mps_InitHn(lbl_805C8CA0->hn, n);
    fn_803D4870();
    fn_803D4B20();
    return 0;
}""")],
}
SCORE = ["fn_803D4F90"]
