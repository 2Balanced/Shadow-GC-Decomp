SCORE = ["fn_803EDD18"]
LINES = ["    work->adxt = adxt;\n", "    hn->cb = &hn->cbtab;\n", "    hn->cbtab.x00 = ((SfdAdxt *)adxt)->x0c;\n",
 "    hn->cbtab.fn[0] = fn_803EEB38;\n", "    hn->cbtab.fn[1] = fn_803EEB10;\n", "    hn->cbtab.fn[2] = fn_803EEAE8;\n",
 "    hn->cbtab.fn[3] = fn_803EEAC0;\n", "    hn->cbtab.fn[4] = fn_803EEA04;\n"]
SJ = "    work->sj = sj;\n"
OLD = LINES[0] + LINES[1] + SJ + "".join(LINES[2:]) + "    fn_803C20F0(adxt, sj);\n"
REPL = {"base": []}
for pos in range(len(LINES) + 1):
    L = list(LINES)
    L.insert(pos, SJ)
    REPL["s%d" % pos] = [(OLD, "".join(L) + "    fn_803C20F0(adxt, sj);\n")]
# adxt store late too
for pos in range(len(LINES)):
    L = list(LINES[1:])
    L.insert(pos, LINES[0])
    L.append(SJ)
    REPL["a%d" % pos] = [(OLD, "".join(L) + "    fn_803C20F0(adxt, sj);\n")]
