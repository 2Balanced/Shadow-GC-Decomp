L = "        ytbl[i] = (i - 16) * 1.164f;\n"
REPL = {
 "base": [],
 "int": [(L, "        ytbl[i] = (int)((i - 16) * 1.164f);\n")],
 "long": [(L, "        ytbl[i] = (long)((i - 16) * 1.164f);\n")],
 "uc": [(L, "        ytbl[i] = (unsigned char)((i - 16) * 1.164f);\n")],
 "ul": [(L, "        ytbl[i] = (unsigned long)((i - 16) * 1.164f);\n")],
 "short": [(L, "        ytbl[i] = (short)((i - 16) * 1.164f);\n")],
 "mask": [(L, "        ytbl[i] = (int)((i - 16) * 1.164f) & 0xFF;\n")],
 "flt": [(L, "        ytbl[i] = (float)(i - 16) * 1.164f;\n")],
}
SCORE = ["fn_803D1C04"]
