L1 = "    for (i = 0; i <= 15; i++) {\n        ytbl[i] = 0;\n    }\n"
REPL = {
 "u32": [(L1, L1.replace("ytbl[i] = 0;", "((unsigned long *)ytbl)[i] = 0;"))],
 "lt": [(L1, L1.replace("i <= 15", "i < 16"))],
 "lt9": [(L1, L1.replace("i <= 15", "i < 9"))],
}
SCORE = ["fn_803D1C04"]
