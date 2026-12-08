SCORE = ["fn_803F5134"]
H = "s32 fn_803F5134(SfdMpvHn *hn, SfdMpvSeq *pic) {"
REPL = {"base": []}
for m in ("once", "off", "twice"):
    REPL["s_" + m] = [(H, "#pragma scheduling %s\n" % m + H)]
