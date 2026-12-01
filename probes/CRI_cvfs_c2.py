H = """static inline CvFsIf *cvfs_AddEntry(const char *name, CvFsIf *vtbl) {
    s32 i;
    for (i = 0; i < 32; i++) {
        if (lbl_805B6154[i].name[0] == '\\0') {
            break;
        }
    }
    if (i == 32) {
        return NULL;
    }
    lbl_805B6154[i].vtbl = vtbl;
    memcpy(lbl_805B6154[i].name, name, strlen(name) + 1);
    return vtbl;
}
"""
F = """static inline s32 cvfs_FreeDev(void) {
    s32 i;
    for (i = 0; i < 32; i++) {
        if (lbl_805B6154[i].name[0] == '\\0') {
            break;
        }
    }
    return i;
}
"""
NEW = "    if (cvfs_SearchDev(name) == NULL) {\n        vtbl = cvfs_AddEntry(name, vtbl);\n    }\n"
D = "    CvFsIf *vtbl;\n\n    (void)cvfs_build_ptr;\n"
B1 = "    if (cvfs_SearchDev(name) == NULL) {\n        i = cvfs_FreeDev();\n        if (i == 32) {\n            vtbl = NULL;\n        } else {\n            lbl_805B6154[i].vtbl = vtbl;\n            memcpy(lbl_805B6154[i].name, name, strlen(name) + 1);\n        }\n    }\n"
B2 = "    if (cvfs_SearchDev(name) == NULL) {\n        i = cvfs_FreeDev();\n        if (i == 32) {\n            vtbl = NULL;\n        } else {\n            dev = &lbl_805B6154[i];\n            dev->vtbl = vtbl;\n            memcpy(dev->name, name, strlen(name) + 1);\n        }\n    }\n"
REPL = {
 "f1": [(H, F), (NEW, B1), (D, "    CvFsIf *vtbl;\n    s32 i;\n\n    (void)cvfs_build_ptr;\n")],
 "f2": [(H, F), (NEW, B1), (D, "    s32 i;\n    CvFsIf *vtbl;\n\n    (void)cvfs_build_ptr;\n")],
 "f3": [(H, F), (NEW, B2), (D, "    CvFsIf *vtbl;\n    s32 i;\n    CvFsDev *dev;\n\n    (void)cvfs_build_ptr;\n")],
 "f4": [(H, F), (NEW, B2), (D, "    CvFsDev *dev;\n    s32 i;\n    CvFsIf *vtbl;\n\n    (void)cvfs_build_ptr;\n")],
}
SCORE = ["cvFsAddDev"]
