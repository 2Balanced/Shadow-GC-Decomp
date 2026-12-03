SCORE = ["fn_803FCDF4"]
OLD = "    *t = rate * (tc->m * 60 + tc->h * 3600 + tc->s) + (tc->f + tc->f_18) * 1000 + tc->half * 500;"
REPL = {
 "tmp": [(OLD, "    s32 sec = tc->m * 60 + tc->h * 3600 + tc->s;\n    *t = sec * rate + (tc->f + tc->f_18) * 1000 + tc->half * 500;")],
 "tmp2": [(OLD, "    s32 sec = tc->m * 60 + tc->h * 3600 + tc->s;\n    *t = rate * sec + (tc->f + tc->f_18) * 1000 + tc->half * 500;")],
 "hfirst": [(OLD, "    *t = rate * (tc->h * 3600 + tc->m * 60 + tc->s) + (tc->f + tc->f_18) * 1000 + tc->half * 500;")],
 "hfirst_r": [(OLD, "    *t = (tc->h * 3600 + tc->m * 60 + tc->s) * rate + (tc->f + tc->f_18) * 1000 + tc->half * 500;")],
 "half1": [(OLD, "    *t = rate * (tc->m * 60 + tc->h * 3600 + tc->s) + tc->half * 500 + (tc->f + tc->f_18) * 1000;")],
 "sfirst": [(OLD, "    *t = rate * (tc->s + tc->m * 60 + tc->h * 3600) + (tc->f + tc->f_18) * 1000 + tc->half * 500;")],
 "u": [("void fn_803FCDF4(s32 rate,", "void fn_803FCDF4(s32 rate,"), (OLD, "    *t = (s32)((u32)rate * (tc->m * 60 + tc->h * 3600 + tc->s)) + (tc->f + tc->f_18) * 1000 + tc->half * 500;")],
}
REPL = {
 "swap": [(OLD, "    *t = (tc->m * 60 + tc->h * 3600 + tc->s) * rate + (tc->f + tc->f_18) * 1000 + tc->half * 500;")],
 "neg": [(OLD, "    *t = rate * (tc->m * 60 + tc->h * 3600 + tc->s) + ((tc->f + tc->f_18) * 1000 + tc->half * 500);")],
 "neg2": [(OLD, "    *t = (tc->f + tc->f_18) * 1000 + (rate * (tc->m * 60 + tc->h * 3600 + tc->s) + tc->half * 500);")],
 "neg3": [(OLD, "    *t = (tc->f + tc->f_18) * 1000 + ((tc->m * 60 + tc->h * 3600 + tc->s) * rate + tc->half * 500);")],
}
