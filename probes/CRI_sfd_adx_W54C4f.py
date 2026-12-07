SCORE = ["fn_803EE504"]
S = "    st2 = SfdAdxR(fn_803C132C(adxt));\n    if (st2 != 0) {\n        lbl_805CA964 = st2;\n    }\n"
REPL = {"base": []}
V = {
 "a": "    if ((st2 = SfdAdxR(fn_803C132C(adxt))) != 0) {\n        lbl_805CA964 = st2;\n    }\n",
 "b": "    st2 = fn_803C132C(adxt);\n    if (SfdAdxR(st2) != 0) {\n        lbl_805CA964 = st2;\n    }\n",
 "c": "    st2 = fn_803C132C(adxt);\n    if (st2 != 0) {\n        lbl_805CA964 = SfdAdxR(st2);\n    }\n",
 "d": "    st2 = SfdAdxR(fn_803C132C(adxt));\n    if (st2 != 0) {\n        lbl_805CA964 = SfdAdxR(st2);\n    }\n",
 "e": "    st2 = SfdAdxR(SfdAdxR(fn_803C132C(adxt)));\n    if (st2 != 0) {\n        lbl_805CA964 = st2;\n    }\n",
 "f": "    st2 = SfdAdxS(adxt);\n    if (st2 != 0) {\n        lbl_805CA964 = st2;\n    }\n",
 "g": "    if ((st2 = fn_803C132C(adxt)) != 0) {\n        lbl_805CA964 = st2;\n    }\n",
}
for k, v in V.items():
    REPL[k] = [(S, v)]
REPL["f"].insert(0, ("static inline s32 SfdAdxR(s32 r) {", "static inline s32 SfdAdxS(void *a) {\n    s32 s = fn_803C132C(a);\n    return s;\n}\n\nstatic inline s32 SfdAdxR(s32 r) {"))
