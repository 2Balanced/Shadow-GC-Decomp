import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cvfs.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("static inline void cvfs_AddDevIf(")
e = SRC.index("\n}\n", a) + 3
OLDF = SRC[a:e]
OLD = OLDF[OLDF.index("    if (found == NULL) {\n"):OLDF.index("    if (vtbl == NULL) {")]
ANCH = "/* Enters `vtbl` under `name`"
SET = "        lbl_805B6154[i].vtbl = vtbl;\n        memcpy(lbl_805B6154[i].name, name, strlen(name) + 1);\n"
PUTS = {
 "ret2": "static inline CvFsIf *cvfs_PutDev(char *name, CvFsIf *vtbl) {\n    s32 i;\n    i = cvfs_FreeDev();\n    if (i == 32) {\n        return NULL;\n    }\n" + SET.replace("        ", "    ") + "    return vtbl;\n}\n\n",
 "ret2e": "static inline CvFsIf *cvfs_PutDev(char *name, CvFsIf *vtbl) {\n    s32 i;\n    i = cvfs_FreeDev();\n    if (i == 32) {\n        return NULL;\n    } else {\n" + SET + "        return vtbl;\n    }\n}\n\n",
 "loc": "static inline CvFsIf *cvfs_PutDev(char *name, CvFsIf *vtbl) {\n    s32 i;\n    CvFsIf *r = vtbl;\n    i = cvfs_FreeDev();\n    if (i == 32) {\n        r = NULL;\n    } else {\n" + SET + "    }\n    return r;\n}\n\n",
 "loc2": "static inline CvFsIf *cvfs_PutDev(char *name, CvFsIf *vtbl) {\n    CvFsIf *r;\n    s32 i;\n    i = cvfs_FreeDev();\n    if (i == 32) {\n        r = NULL;\n    } else {\n" + SET + "        r = vtbl;\n    }\n    return r;\n}\n\n",
 "tern": "static inline CvFsIf *cvfs_PutDev(char *name, CvFsIf *vtbl) {\n    s32 i;\n    i = cvfs_FreeDev();\n    if (i != 32) {\n" + SET + "    }\n    return (i == 32) ? NULL : vtbl;\n}\n\n",
}
EXPR = {
 "a": "    vtbl = (found != NULL) ? vtbl : cvfs_PutDev(name, vtbl);\n",
 "b": "    vtbl = (found == NULL) ? cvfs_PutDev(name, vtbl) : vtbl;\n",
}
REPL = {}
for pk, p in PUTS.items():
    for ek, ex in EXPR.items():
        REPL[pk + ek] = [(OLD, ex), (ANCH, p + ANCH)]
SCORE = ["cvFsAddDev"]
