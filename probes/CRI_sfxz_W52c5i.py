L2 = "    for (j = 9; j < 17; j++) {\n        tbl[j] = lo;\n    }\n"
REPL = {
 "cont_i": [(L2, "    for (; i < 17; i++) {\n        tbl[i] = lo;\n    }\n")],
 "j_eq_i": [(L2, "    for (j = i; j < 17; j++) {\n        tbl[j] = lo;\n    }\n")],
 "j_is_i2": [(L2, "    j = i;\n    for (; j < 17; j++) {\n        tbl[j] = lo;\n    }\n")],
 "cont_i_le": [(L2, "    for (; i <= 16; i++) {\n        tbl[i] = lo;\n    }\n")],
}
SCORE = ["fn_803D22F4"]
