SCORE = ["fn_803EE504"]
A = "s32 fn_803EE504(SfdAdxHn *hn) {\n    s32 err;"
E = "    SfdAdxSetInfo(hn);\n    SfdAdxSetFreq(hn);\n    SfdAdxPutTime(hn);\n    return err;\n}\n"
REPL = {"base": []}
for n, w, call in [("i1", "", "hn"), ("i2", "    hn = (SfdAdxHn *)hn;\n", "hn"), ("i3", "", "(SfdAdxHn *)hn")]:
    REPL[n] = [(A, "static inline s32 SfdAdxServer(SfdAdxHn *hn) {\n    s32 err;"), ("    SfdAdxWork *work;\n    if (fn_803FC0D8(hn, 6) == 0) {", "    SfdAdxWork *work;\n" + w + "    if (fn_803FC0D8(hn, 6) == 0) {"), (E, E + "\ns32 fn_803EE504(SfdAdxHn *hn) {\n    return SfdAdxServer(%s);\n}\n" % call)]
for k in list(REPL):
    if k == "base":
        continue
    REPL[k + "m"] = [(REPL[k][0][0], "#pragma inline_max_size(10000)\n" + REPL[k][0][1])] + REPL[k][1:]
