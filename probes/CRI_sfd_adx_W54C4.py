SCORE = ["fn_803EE504"]
D = """s32 fn_803EE504(SfdAdxHn *hn) {
    s32 err;
    s32 len;
    s32 st;
    void *tst;
    s32 st2;
    void *adxt;
    SfdAdxWork *work;
"""
REPL = {"base": []}
decls = ["    s32 err;\n", "    s32 len;\n", "    s32 st;\n", "    void *tst;\n", "    s32 st2;\n", "    void *adxt;\n", "    SfdAdxWork *work;\n"]
for pos in range(len(decls) + 1):
    for init in (0, 1):
        dl = list(decls)
        dl.insert(pos, "    SfdAdxHn *hn = hn0;\n" if init else "    SfdAdxHn *hn;\n")
        body = "s32 fn_803EE504(SfdAdxHn *hn0) {\n" + "".join(dl)
        rep = [(D, body)]
        if not init:
            rep.append(("    if (fn_803FC0D8(hn, 6) == 0) {\n        return 0;\n    }\n    if (fn_803EF280(hn, hn->x2010) == 1) {", "    hn = hn0;\n    if (fn_803FC0D8(hn, 6) == 0) {\n        return 0;\n    }\n    if (fn_803EF280(hn, hn->x2010) == 1) {"))
        REPL["c%d%s" % (pos, "i" if init else "")] = rep
# swap err/len
REPL["sw"] = [(D, D.replace("    s32 err;\n    s32 len;\n", "    s32 len;\n    s32 err;\n"))]
