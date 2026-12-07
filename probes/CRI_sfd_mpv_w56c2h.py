SCORE = ["fn_803F6DB8"]
CALL = "            mpv = hn->work->mpv;\n            err = SfdMpvSkipDec(hn, sj, mpv);\n"
S2 = (CALL, "            s = sj;\n            mpv = hn->work->mpv;\n            err = SfdMpvSkipDec(hn, s, mpv);\n")
ST = "    *more = 0;\n    w = hn->work;\n    n = hn->x1FC8;\n    hn->x978 = 0;\n"
REPL = {
 "o1": [S2, (ST, "    *more = 0;\n    n = hn->x1FC8;\n    w = hn->work;\n    hn->x978 = 0;\n")],
 "o2": [S2, (ST, "    w = hn->work;\n    *more = 0;\n    n = hn->x1FC8;\n    hn->x978 = 0;\n")],
 "o3": [S2, (ST, "    *more = 0;\n    n = hn->x1FC8;\n    hn->x978 = 0;\n    w = hn->work;\n")],
}
