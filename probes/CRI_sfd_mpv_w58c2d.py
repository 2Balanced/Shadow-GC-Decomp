SCORE = ["fn_803F5134"]
F0 = "    fsize = ysize + (csize * 2 + 0x20);\n"
P0 = "    psize = ph * ((pw + 31) / 32 * 32) + (ph / 2 * ((pw / 2 + 31) / 32 * 32) * 2 + 0x20);\n"
F1 = "    fsize = ysize + csize * 2 + 0x20;\n"
P1 = "    psize = ph * ((pw + 31) / 32 * 32) + ph / 2 * ((pw / 2 + 31) / 32 * 32) * 2 + 0x20;\n"
REPL = {"base": [], "f": [(F0, F1)], "p": [(P0, P1)], "fp": [(F0, F1), (P0, P1)]}
