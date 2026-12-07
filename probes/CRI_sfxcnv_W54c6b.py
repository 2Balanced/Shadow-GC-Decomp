import os, itertools
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "sfxcnv.c"), newline="").read().replace("\r\n", "\n")
ANCH = "/* Whether the picture is converted upside down. */\n"
RDEF = "static inline int sfxcnv_R(int r) {\n    return r;\n}\n\n"
C = {
 "a": ("fn_803D102C() == 1", "sfxcnv_R(fn_803D102C()) == 1"),
 "b": ("switch (fn_803CFA34(hn))", "switch (sfxcnv_R(fn_803CFA34(hn)))"),
 "c": ("fn_803CF8DC(frm->sud, frm->sud_size) == 1", "sfxcnv_R(fn_803CF8DC(frm->sud, frm->sud_size)) == 1"),
 "d": ("fn_803CFA2C(hn) == 0", "sfxcnv_R(fn_803CFA2C(hn)) == 0"),
 "e": ("fn_803CFA24(hn) == 1", "sfxcnv_R(fn_803CFA24(hn)) == 1"),
 "f": ("fn_803D1460(hn->ahn) != 1", "sfxcnv_R(fn_803D1460(hn->ahn)) != 1"),
 "g": ("hn->compo = fn_803D1024(frm, \"COMPO\");", "hn->compo = sfxcnv_R(fn_803D1024(frm, \"COMPO\"));"),
}
REPL = {}
keys = sorted(C)
for n in (1, 2, 3):
    for sub in itertools.combinations(keys, n):
        REPL["R" + "".join(sub)] = [(ANCH, RDEF + ANCH)] + [C[k] for k in sub]
SCORE = ["fn_803CFF44"]
