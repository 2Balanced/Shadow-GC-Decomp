SCORE = ["fn_803FEB30"]
REPL = {}
S = "        sec = tst->help.a / tst->help.b;\n"
REPL["a1"] = [(S, ""), ("tst, (s32)sec, msec,", "tst, (s32)(tst->help.a / tst->help.b), msec,")]
REPL["a2"] = [(S, "        sec = tst->help.a / tst->help.b;\n        sec = sec;\n")]
REPL["a3"] = [(S, "        sec = help / tst->help.b;\n")]
REPL["a4"] = [(S, ""), ("tst, (s32)sec, msec,", "tst, (s32)(help / tst->help.b), msec,")]
REPL["a5"] = [(S, "        n = tst->help.a / tst->help.b;\n"), ("tst, (s32)sec, msec,", "tst, n, msec,")]
M = "        msec = fn_80402344(1000, help, tst->help.b);\n"
REPL["b1"] = [(S, ""), (M, ""), ("tst, (s32)sec, msec,", "tst, (s32)(tst->help.a / tst->help.b), fn_80402344(1000, help, tst->help.b),")]
REPL["b2"] = [(S, ""), ("tst, (s32)sec, msec,", "tst, (s32)(tst->help.a / tst->help.b), msec,")]
REPL["b3"] = [(M, ""), ("tst, (s32)sec, msec,", "tst, (s32)sec, fn_80402344(1000, help, tst->help.b),")]
