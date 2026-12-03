SCORE = ["fn_803F5858"]
OLD = "    s32 n = tc->v.f + tc->v.tref + 1 + fld / 2;\n"
forms = {
 "a": "    s32 n = tc->v.f + (tc->v.tref + 1) + fld / 2;\n",
 "b": "    s32 n = tc->v.f + tc->v.tref + 1 + fld / 2;\n",
 "c": "    s32 n = (tc->v.tref + 1) + tc->v.f + fld / 2;\n",
 "d": "    s32 n = fld / 2 + (tc->v.f + (tc->v.tref + 1));\n",
 "e": "    s32 n = fld / 2 + tc->v.f + (tc->v.tref + 1);\n",
 "h": "    s32 n = fld / 2 + (tc->v.tref + 1 + tc->v.f);\n",
 "i": "    s32 n = tc->v.f + 1 + tc->v.tref + fld / 2;\n",
 "k": "    s32 n = tc->v.tref + tc->v.f + 1 + fld / 2;\n",
 "l": "    s32 n = 1 + tc->v.tref + tc->v.f + fld / 2;\n",
 "m": "    s32 n = tc->v.f + (1 + tc->v.tref) + fld / 2;\n",
 "o": "    s32 n = tc->v.f + (tc->v.tref + 1 + fld / 2);\n",
 "p": "    s32 n = tc->v.f + (fld / 2 + (tc->v.tref + 1));\n",
 "q": "    s32 n = tc->v.f + (tc->v.tref + 1) + (fld >> 1);\n",
 "r": "    s32 n = tc->v.f + tc->v.tref + (1 + fld / 2);\n",
}
REPL = {k: [(OLD, v)] for k, v in forms.items()}
