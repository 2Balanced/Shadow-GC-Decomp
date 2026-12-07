SCORE = ["fn_803EDD18"]
# Wave 55 (C4): with fn_803C20F0(adxt, sj), the position of `hn->cb = &hn->cbtab;` among the stores
# (retail keeps the address in r10, live across the callback addresses).
LINES = ["    work->adxt = adxt;\n", "    work->sj = sj;\n", "    hn->cbtab.x00 = ((SfdAdxt *)adxt)->x0c;\n",
 "    hn->cbtab.fn[0] = fn_803EEB38;\n", "    hn->cbtab.fn[1] = fn_803EEB10;\n", "    hn->cbtab.fn[2] = fn_803EEAE8;\n",
 "    hn->cbtab.fn[3] = fn_803EEAC0;\n", "    hn->cbtab.fn[4] = fn_803EEA04;\n"]
CB = "    hn->cb = &hn->cbtab;\n"
OLD = "    work->adxt = adxt;\n" + CB + "    work->sj = sj;\n" + "".join(LINES[2:]) + "    fn_803C20F0(adxt, sj);\n"
REPL = {"base": []}
for pos in range(len(LINES) + 1):
    L = list(LINES)
    L.insert(pos, CB)
    REPL["c%d" % pos] = [(OLD, "".join(L) + "    fn_803C20F0(adxt, sj);\n")]
