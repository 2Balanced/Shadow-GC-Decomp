import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cvfs.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("static inline void cvfs_AddDevIf(")
e = SRC.index("\n}\n", a) + 3
OLDF = SRC[a:e]
SET = "        lbl_805B6154[i].vtbl = vtbl;\n        memcpy(lbl_805B6154[i].name, name, strlen(name) + 1);\n"
PUTS = {
 "w": "static inline CvFsIf *cvfs_PutDev(char *name, CvFsIf *vtbl) {\n    s32 i;\n    i = cvfs_FreeDev();\n    if (i == 32) {\n        vtbl = NULL;\n    } else {\n" + SET + "    }\n    return vtbl;\n}\n\n",
 "r2": "static inline CvFsIf *cvfs_PutDev(char *name, CvFsIf *vtbl) {\n    s32 i;\n    i = cvfs_FreeDev();\n    if (i == 32) {\n        return NULL;\n    }\n" + SET.replace("        ", "    ") + "    return vtbl;\n}\n\n",
}
ERR = """static inline void cvfs_EntryErr(CvFsIf *vtbl) {
    if (vtbl == NULL) {
        cvfs_Error("cvFsAddDev #3:failed added a device");
        return;
    }
    if (vtbl->entryErrFunc != NULL) {
        vtbl->entryErrFunc((CvFsErrFunc)fn_803C7F50, NULL);
    }
}

"""
BODS = {
 "a": "static inline void cvfs_AddDevIf(char *name, CvFsIf *found, CvFsIf *vtbl) {\n    cvfs_EntryErr((found != NULL) ? vtbl : cvfs_PutDev(name, vtbl));\n}\n",
 "b": "static inline void cvfs_AddDevIf(char *name, CvFsIf *found, CvFsIf *vtbl) {\n    cvfs_EntryErr((found == NULL) ? cvfs_PutDev(name, vtbl) : vtbl);\n}\n",
}
REPL = {}
for pk, p in PUTS.items():
    for bk, b in BODS.items():
        REPL[pk + bk] = [(OLDF, p + ERR + b)]
SCORE = ["cvFsAddDev"]
