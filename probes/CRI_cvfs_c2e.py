O = """    vtbl = cvfs_CallGetIf(getif);
    if (cvfs_SearchDev(name) == NULL) {
        i = cvfs_FreeDev();
        if (i == 32) {
            vtbl = NULL;
        } else {
            lbl_805B6154[i].vtbl = vtbl;
            memcpy(lbl_805B6154[i].name, name, strlen(name) + 1);
        }
    }
    if (vtbl == NULL) {
        cvfs_Error("cvFsAddDev #3:failed added a device");
        return;
    }
    if (vtbl->entryErrFunc != NULL) {
        vtbl->entryErrFunc((CvFsErrFunc)fn_803C7F50, NULL);
    }
}
"""
H = """static inline void cvfs_AddDevIf(char *name, CvFsIf *vtbl) {
    s32 i;
    if (cvfs_SearchDev(name) == NULL) {
        i = cvfs_FreeDev();
        if (i == 32) {
            vtbl = NULL;
        } else {
            lbl_805B6154[i].vtbl = vtbl;
            memcpy(lbl_805B6154[i].name, name, strlen(name) + 1);
        }
    }
    if (vtbl == NULL) {
        cvfs_Error("cvFsAddDev #3:failed added a device");
        return;
    }
    if (vtbl->entryErrFunc != NULL) {
        vtbl->entryErrFunc((CvFsErrFunc)fn_803C7F50, NULL);
    }
}

"""
A = "/* Adds a device: `getif` returns its interface table. */\nvoid cvFsAddDev("
HP = "static inline void cvfs_AddDevIf(char *name, CvFsIf *vtbl) {\n    s32 i;\n"
def hv(newhead):
    return H.replace(HP, newhead)
SD = "    u32 i;\n    s32 n = strlen(name);\n    for (i = 0; i < 32; i++) {\n        if (fn_803AC8DC(name, lbl_805B6154[i].name, n) == 0) {\n"
X2 = [(A, hv("static inline void cvfs_AddDevIf(char *name, CvFsGetIf getif) {\n    CvFsIf *vtbl = cvfs_CallGetIf(getif);\n    s32 i;\n") + A), (O, "    cvfs_AddDevIf(name, getif);\n}\n")]
H2 = """static inline void cvfs_AddDevIf2(char *name, CvFsIf *vtbl, CvFsIf *found) {
    s32 i;
    if (found == NULL) {
        i = cvfs_FreeDev();
        if (i == 32) {
            vtbl = NULL;
        } else {
            lbl_805B6154[i].vtbl = vtbl;
            memcpy(lbl_805B6154[i].name, name, strlen(name) + 1);
        }
    }
    if (vtbl == NULL) {
        cvfs_Error("cvFsAddDev #3:failed added a device");
        return;
    }
    if (vtbl->entryErrFunc != NULL) {
        vtbl->entryErrFunc((CvFsErrFunc)fn_803C7F50, NULL);
    }
}

"""
H3 = H2.replace("char *name, CvFsIf *vtbl, CvFsIf *found", "char *name, CvFsIf *found, CvFsIf *vtbl")
W2 = "static inline CvFsIf *cvfs_CallGetIf(CvFsGetIf f) {\n    return f();\n}\n"
H4 = H3.replace("CvFsIf *found, CvFsIf *vtbl", "s32 nf, CvFsIf *vtbl").replace("if (found == NULL)", "if (nf)")
H5 = H3.replace("char *name, CvFsIf *found, CvFsIf *vtbl", "CvFsIf *found, CvFsIf *vtbl, char *name")
R2 = [(O, "    cvfs_AddDevIf2(name, cvfs_SearchDev(name), cvfs_CallGetIf(getif));\n}\n"), (W2, "static inline CvFsIf *cvfs_CallGetIf(CvFsGetIf f) {\n    CvFsIf *v = f();\n    return v;\n}\n")]
IF = "    if (found == NULL) {\n        i = cvfs_FreeDev();\n        if (i == 32) {\n            vtbl = NULL;\n        } else {\n            lbl_805B6154[i].vtbl = vtbl;\n            memcpy(lbl_805B6154[i].name, name, strlen(name) + 1);\n        }\n    }\n"
LOOP = "        for (i = 0; i < 32; i++) {\n            if (lbl_805B6154[i].name[0] == '\0') {\n                break;\n            }\n        }\n"
SDO = "    u32 i;\n    s32 n = strlen(name);\n    for (i = 0; i < 32; i++) {\n        if (fn_803AC8DC(name, lbl_805B6154[i].name, n) == 0) {\n"
CHK = "    if (vtbl == NULL) {\n        cvfs_Error(\"cvFsAddDev #3:failed added a device\");\n"
GO = "    if (found != NULL) {\n        goto check;\n    }\n    i = cvfs_FreeDev();\n    if (i == 32) {\n        vtbl = NULL;\n    } else {\n        lbl_805B6154[i].vtbl = vtbl;\n        memcpy(lbl_805B6154[i].name, name, strlen(name) + 1);\n    }\ncheck:\n"
WH = "    while (found == NULL) {\n        i = cvfs_FreeDev();\n        if (i == 32) {\n            vtbl = NULL;\n        } else {\n            lbl_805B6154[i].vtbl = vtbl;\n            memcpy(lbl_805B6154[i].name, name, strlen(name) + 1);\n        }\n        break;\n    }\n"
DO = "    do {\n        if (found != NULL) {\n            break;\n        }\n        i = cvfs_FreeDev();\n        if (i == 32) {\n            vtbl = NULL;\n            break;\n        }\n        lbl_805B6154[i].vtbl = vtbl;\n        memcpy(lbl_805B6154[i].name, name, strlen(name) + 1);\n    } while (0);\n"
FD = "static inline s32 cvfs_FreeDev(void) {\n    s32 i;\n    for (i = 0; i < 32; i++) {\n        if (lbl_805B6154[i].name[0] == '\\0') {\n            break;\n        }\n    }\n    return i;\n}\n"
SDB = "    u32 i;\n    s32 n = strlen(name);\n    for (i = 0; i < 32; i++) {\n        if (fn_803AC8DC(name, lbl_805B6154[i].name, n) == 0) {\n            return lbl_805B6154[i].vtbl;\n        }\n    }\n    return NULL;\n"
REPL = {
 "r2": [(A, H3 + A)] + R2,
 "x1": [(A, H3 + A)] + R2 + [(SDB, "    u32 i;\n    s32 n = strlen(name);\n    for (i = 0; i < 32; i++) {\n        if (fn_803AC8DC(name, lbl_805B6154[i].name, n) == 0) {\n            break;\n        }\n    }\n    if (i < 32) {\n        return lbl_805B6154[i].vtbl;\n    }\n    return NULL;\n")],
 "x2": [(A, H3 + A)] + R2 + [(SDB, "    u32 i;\n    s32 n = strlen(name);\n    for (i = 0; i < 32; i++) {\n        if (fn_803AC8DC(name, lbl_805B6154[i].name, n) == 0) {\n            return lbl_805B6154[i].vtbl;\n        }\n    }\n    return 0;\n")],
 "x3": [(A, H3 + A)] + R2 + [(SDB, "    u32 i;\n    s32 n = strlen(name);\n    CvFsIf *v = NULL;\n    for (i = 0; i < 32; i++) {\n        if (fn_803AC8DC(name, lbl_805B6154[i].name, n) == 0) {\n            v = lbl_805B6154[i].vtbl;\n            break;\n        }\n    }\n    return v;\n")],
}
SCORE = ["cvFsAddDev"]
