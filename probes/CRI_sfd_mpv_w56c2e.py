SCORE = ["fn_803F6DB8"]
CALL = "            mpv = hn->work->mpv;\n            err = SfdMpvSkipDec(hn, sj, mpv);\n"
REPL = {
 "s1": [(CALL, "            mpv = hn->work->mpv;\n            s = sj;\n            err = SfdMpvSkipDec(hn, s, mpv);\n")],
 "s2": [(CALL, "            s = sj;\n            mpv = hn->work->mpv;\n            err = SfdMpvSkipDec(hn, s, mpv);\n")],
 "s3": [(CALL, "            SfdSj *s2 = sj;\n            mpv = hn->work->mpv;\n            err = SfdMpvSkipDec(hn, s2, mpv);\n")],
 "s4": [(CALL, "            mpv = hn->work->mpv;\n            {\n                SfdSj *s2 = sj;\n                err = SfdMpvSkipDec(hn, s2, mpv);\n            }\n")],
}
