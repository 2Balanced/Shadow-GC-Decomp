A = "void cvFsAddDev(char *name, CvFsGetIf getif, void *x) {\n"
W = "static inline CvFsIf *cvfs_CallGetIf(CvFsGetIf f) {\n    return f();\n}\n\n"
C = "    vtbl = getif();\n"
G = [(A, W + A), (C, "    vtbl = cvfs_CallGetIf(getif);\n")]
F = """    for (i = 0; i < 32; i++) {
        if (lbl_805B6154[i].name[0] == '\\0') {
            break;
        }
    }
    return i;
"""
F2 = """    for (i = 0; i < 32; i++) {
        if (lbl_805B6154[i].name[0] == '\\0') {
            return i;
        }
    }
    return 32;
"""
F3 = """    for (i = 0; i < 32; i++) {
        if (lbl_805B6154[i].name[0] == '\\0') {
            return i;
        }
    }
    return i;
"""
S = "    if (cvfs_SearchDev(name) == NULL) {\n        i = cvfs_FreeDev();\n"
S2 = "    if (cvfs_SearchDev(name) != NULL) {\n    } else {\n        i = cvfs_FreeDev();\n"
D = "    CvFsIf *vtbl;\n    s32 i;\n"
REPL = {
 "g1": G,
 "k1": G + [(S, "    found = cvfs_SearchDev(name);\n    if (found == NULL) {\n        i = cvfs_FreeDev();\n"), (D, "    CvFsIf *vtbl;\n    CvFsIf *found;\n    s32 i;\n")],
 "k2": G + [(S, "    found = cvfs_SearchDev(name);\n    if (found == NULL) {\n        i = cvfs_FreeDev();\n"), (D, "    CvFsIf *found;\n    CvFsIf *vtbl;\n    s32 i;\n")],
 "k3": G + [(S, "    if (cvfs_SearchDev(name) == NULL) {\n        for (i = 0; i < 32; i++) {\n            if (lbl_805B6154[i].name[0] == 0) {\n                break;\n            }\n        }\n")],
}
SCORE = ["cvFsAddDev"]
