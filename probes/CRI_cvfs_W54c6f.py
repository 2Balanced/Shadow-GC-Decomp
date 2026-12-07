import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cvfs_W54c6e.py")).read())
base = REPL["r2a"]
S = SRC[SRC.index("static inline CvFsIf *cvfs_SearchDev("):]
S = S[:S.index("\n}\n") + 3]
CALL = "    cvfs_AddDevIf(name, cvfs_SearchDev(name), cvfs_CallGetIf(getif));\n"
V = {
 "parm0": ("static inline CvFsIf *cvfs_SearchDevA(const char *name, u32 i) {\n    s32 n = strlen(name);\n    for (; i < 32; i++) {\n", "cvfs_SearchDevA(name, 0)"),
 "parm0n": ("static inline CvFsIf *cvfs_SearchDevA(u32 i, const char *name) {\n    s32 n = strlen(name);\n    for (; i < 32; i++) {\n", "cvfs_SearchDevA(0, name)"),
 "nfirst": ("static inline CvFsIf *cvfs_SearchDevA(const char *name) {\n    s32 n = strlen(name);\n    u32 i = 0;\n    for (; i < 32; i++) {\n", "cvfs_SearchDevA(name)"),
 "while": ("static inline CvFsIf *cvfs_SearchDevA(const char *name) {\n    u32 i;\n    s32 n = strlen(name);\n    i = 0;\n    while (i < 32) {\n", "cvfs_SearchDevA(name)"),
}
TAILS = {"while": "        }\n        i++;\n    }\n    return NULL;\n}\n"}
REPL = {}
for k, (head, call) in V.items():
    body = S[S.index("        if (fn_803AC8DC"):]
    if k == "while":
        body = body[:body.index("        }\n    }\n")] + TAILS["while"]
    fn = head + body
    REPL[k] = base + [(S, S + "\n" + fn), (CALL, CALL.replace("cvfs_SearchDev(name)", call))]
SCORE = ["cvFsAddDev"]
