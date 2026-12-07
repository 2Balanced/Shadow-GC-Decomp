# Wave 55 (C6): cvFsAddDev, the search counter as the caller's variable through a pointer
# (numbered with the caller's locals, below the ternary's temporaries).
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cvfs_W55c6a.py")).read())
BASE = dict(REPL)
S = SRC[SRC.index("static inline CvFsIf *cvfs_SearchDev("):]
S = S[:S.index("\n}\n") + 3]
SP = {
 "a": "static inline CvFsIf *cvfs_SearchDevP(const char *name, u32 *pi) {\n    s32 n = strlen(name);\n    for (*pi = 0; *pi < 32; (*pi)++) {\n        if (fn_803AC8DC(name, lbl_805B6154[*pi].name, n) == 0) {\n            return lbl_805B6154[*pi].vtbl;\n        }\n    }\n    return NULL;\n}\n",
 "b": "static inline CvFsIf *cvfs_SearchDevP(u32 *pi, const char *name) {\n    s32 n = strlen(name);\n    for (*pi = 0; *pi < 32; (*pi)++) {\n        if (fn_803AC8DC(name, lbl_805B6154[*pi].name, n) == 0) {\n            return lbl_805B6154[*pi].vtbl;\n        }\n    }\n    return NULL;\n}\n",
}
CALLS = {"a": "cvfs_SearchDevP(name, &k)", "b": "cvfs_SearchDevP(&k, name)"}
CALL = "    cvfs_AddDevIf(name, cvfs_SearchDev(name), cvfs_CallGetIf(getif));\n"
DECL = "void cvFsAddDev(char *name, CvFsGetIf getif, void *x) {\n"
REPL = {}
for bk in ("n1", "n2", "if"):
    for sk in SP:
        for dk, dtxt in (("t", "    u32 k;\n"),):
            r = list(BASE.get(bk, []))
            r += [(S, S + "\n" + SP[sk]), (CALL, CALL.replace("cvfs_SearchDev(name)", CALLS[sk])), (DECL, DECL + dtxt)]
            REPL[bk + sk + dk] = r
SCORE = ["cvFsAddDev"]
