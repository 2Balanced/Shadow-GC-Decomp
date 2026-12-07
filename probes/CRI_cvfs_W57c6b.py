# Wave 57 (C6): colsim (scratch scripts over the traced graphs of cvFsGetFileSize and cvFsOpen) wants the
# second device search (cvfs_GetDevice's first cvfs_SearchDev) without its name-parameter copy and its
# strlen copies in both functions. Variants of cvfs_GetDevice / the search.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cvfs.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("static inline CvFsIf *cvfs_GetDevice(")
e = SRC.index("s32 cvFsGetFileSize(")
GD = SRC[a:e]
s = SRC.index("static inline CvFsIf *cvfs_SearchDev(")
SD = SRC[s:SRC.index("\n}\n", s) + 3]
Z = "'" + chr(92) + "0'"
HEAD = "static inline CvFsIf *cvfs_GetDevice(char *dev, char *path, const char *fname) {\n"
PRE = ("    if (dev[0] == Z) {\n        cvfs_GetDefDev(d);\n        if (dev[0] == Z) {\n            return NULL;\n"
       "        }\n    }\n    cvfs_AddVolume(d, path);\n").replace("Z", Z)
TAIL3 = ("    if (vtbl == NULL) {\n        cvfs_GetDefDev(d);\n        vtbl = cvfs_SearchDev(d);\n        if (vtbl == NULL) {\n"
         "            return NULL;\n        }\n        strcpy(path, fname);\n    }\n    return vtbl;\n}\n\n")
V = {}
# f2: second search via dev, third via d (wave 57 first probe: cvFsOpen 17 rows)
V["f2"] = GD.replace("    cvfs_AddVolume(d, path);\n    vtbl = cvfs_SearchDev(d);\n", "    cvfs_AddVolume(d, path);\n    vtbl = cvfs_SearchDev(dev);\n")
# f6: second search written out in GetDevice (own i, n; break then a conditional)
V["f6"] = HEAD + "    CvFsIf *vtbl;\n    char *d = dev;\n    u32 i;\n    s32 n;\n" + PRE + \
    "    n = strlen(d);\n    for (i = 0; i < 32; i++) {\n        if (fn_803AC8DC(d, lbl_805B6154[i].name, n) == 0) {\n            break;\n        }\n    }\n    vtbl = (i < 32) ? lbl_805B6154[i].vtbl : NULL;\n" + TAIL3
# f10: second search written out, result through a goto
V["f10"] = HEAD + "    CvFsIf *vtbl;\n    char *d = dev;\n    u32 i;\n    s32 n;\n" + PRE + \
    "    n = strlen(d);\n    vtbl = NULL;\n    for (i = 0; i < 32; i++) {\n        if (fn_803AC8DC(d, lbl_805B6154[i].name, n) == 0) {\n            vtbl = lbl_805B6154[i].vtbl;\n            break;\n        }\n    }\n" + TAIL3
# f11: written out with a goto past the not-found value
V["f11"] = HEAD + "    CvFsIf *vtbl;\n    char *d = dev;\n    u32 i;\n    s32 n;\n" + PRE + \
    "    n = strlen(d);\n    for (i = 0; i < 32; i++) {\n        if (fn_803AC8DC(d, lbl_805B6154[i].name, n) == 0) {\n            vtbl = lbl_805B6154[i].vtbl;\n            goto found;\n        }\n    }\n    vtbl = NULL;\nfound:\n" + TAIL3
# f12: as f11, n and i declared the other way
V["f12"] = V["f11"].replace("    u32 i;\n    s32 n;\n", "    s32 n;\n    u32 i;\n")
# f13: as f11, vtbl declared last
V["f13"] = V["f11"].replace("    CvFsIf *vtbl;\n    char *d = dev;\n    u32 i;\n    s32 n;\n", "    char *d = dev;\n    u32 i;\n    s32 n;\n    CvFsIf *vtbl;\n")
REPL = {k: [(GD, v)] for k, v in V.items()}
SCORE = ["cvFsGetFileSize", "cvFsOpen"]
