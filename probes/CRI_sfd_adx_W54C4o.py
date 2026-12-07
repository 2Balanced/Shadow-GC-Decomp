SCORE = ["fn_803EE000"]
H = "    s32 found;\n    u8 *p;\n    found = 0;\n"
REPL = {"base": []}
W = {
 "len": "    len = (s32)len;\n",
 "hn": "    hn = (SfdAdxHn *)hn;\n",
 "buf": "    buf = (u8 *)buf;\n",
 "lenhn": "    len = (s32)len;\n    hn = (SfdAdxHn *)hn;\n",
}
for k, w in W.items():
    REPL[k] = [(H, "    s32 found;\n    u8 *p;\n" + w + "    found = 0;\n")]
REPL["call_r"] = [("        n = SfdAdxFindHdr(hn, buf, len) - buf;", "        n = SfdAdxFindHdr(hn, buf, SfdAdxR(len)) - buf;")]
REPL["call_h"] = [("        n = SfdAdxFindHdr(hn, buf, len) - buf;", "        n = SfdAdxFindHdr((SfdAdxHn *)hn, buf, len) - buf;")]
