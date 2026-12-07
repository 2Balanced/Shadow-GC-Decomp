SCORE = ["fn_803EE000"]
D = "    s32 n;\n    s32 pos;\n    SfdAdxWork *work;\n    *out = 0;\n"
FH = "        n = SfdAdxFindHdr(hn, buf, len) - buf;\n"
REPL = {
 "h1": [(D, "    s32 n;\n    s32 pos;\n    SfdAdxWork *work;\n    u8 *h;\n    *out = 0;\n"), (FH, "        h = SfdAdxFindHdr(hn, buf, len);\n        n = h - buf;\n")],
 "h2": [(D, "    u8 *h;\n" + D), (FH, "        h = SfdAdxFindHdr(hn, buf, len);\n        n = h - buf;\n")],
 "h3": [(FH, "        {\n            u8 *h = SfdAdxFindHdr(hn, buf, len);\n            n = h - buf;\n        }\n")],
 "h4": [(FH, "        n = -(buf - SfdAdxFindHdr(hn, buf, len));\n")],
 "h5": [(FH, "        n = (s32)SfdAdxFindHdr(hn, buf, len) - (s32)buf;\n")],
 "n0": [(D, D.replace("    *out = 0;\n", "    n = 0;\n    *out = 0;\n"))],
 "n1": [(D, "    s32 n = 0;\n    s32 pos;\n    SfdAdxWork *work;\n    *out = 0;\n")],
}
