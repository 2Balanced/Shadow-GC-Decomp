L0 = "    for (i = 0; i < 9; i++) {\n        tbl[i] = 0;\n    }\n"
REPL = {
 "u8": [(L0, L0.replace("tbl[i] = 0;", "((unsigned char *)tbl)[i] = 0;"))],
 "u16": [(L0, L0.replace("tbl[i] = 0;", "((unsigned short *)tbl)[i] = 0;"))],
 "le": [(L0, L0.replace("i < 9", "i <= 8"))],
 "flt": [(L0, L0.replace("tbl[i] = 0;", "((float *)tbl)[i] = 0;"))],
}
SCORE = ["fn_803D22F4"]
