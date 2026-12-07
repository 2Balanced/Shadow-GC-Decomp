import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cvfs.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("static inline void cvfs_AddDevIf(")
e = SRC.index("\n}\n", a) + 3
OLDF = SRC[a:e]
OLD = OLDF[OLDF.index("    if (found == NULL) {\n"):OLDF.index("    if (vtbl == NULL) {")]
T1 = [(OLD, "    vtbl = (found != NULL) ? vtbl : cvfs_PutDev(name, vtbl);\n"), ("/* Enters `vtbl` under `name`", """static inline CvFsIf *cvfs_PutDev(char *name, CvFsIf *vtbl) {
    s32 i;
    i = cvfs_FreeDev();
    if (i == 32) {
        vtbl = NULL;
    } else {
        lbl_805B6154[i].vtbl = vtbl;
        memcpy(lbl_805B6154[i].name, name, strlen(name) + 1);
    }
    return vtbl;
}

/* Enters `vtbl` under `name`""")]
S = SRC[SRC.index("static inline CvFsIf *cvfs_SearchDev("):]
S = S[:S.index("\n}\n") + 3]
CALL = "    cvfs_AddDevIf(name, cvfs_SearchDev(name), cvfs_CallGetIf(getif));\n"
def search(name, decl, init=""):
    s = S.replace("cvfs_SearchDev(", name + "(").replace("    u32 i;\n    s32 n = strlen(name);\n", decl)
    return s
VAR = {
 "n_i": "    s32 n = strlen(name);\n    u32 i;\n",
 "i_n2": "    u32 i;\n    s32 n;\n    n = strlen(name);\n",
 "n_i2": "    s32 n;\n    u32 i;\n    n = strlen(name);\n",
 "si": "    s32 i;\n    s32 n = strlen(name);\n",
}
REPL = {"base": T1}
for k, d in VAR.items():
    REPL["sh_" + k] = T1 + [(S, search("cvfs_SearchDev", d))]
    REPL["own_" + k] = T1 + [(S, S + "\n" + search("cvfs_SearchDevA", d)), (CALL, CALL.replace("cvfs_SearchDev(", "cvfs_SearchDevA("))]
SCORE = ["cvFsAddDev", "cvFsGetFileSize", "cvFsOpen"]
