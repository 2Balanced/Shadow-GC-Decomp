# Wave 57 (C6): on top of W57c6b f11 (cvfs_GetDevice's first search written out with a goto), the other
# searches written out as well, and AddVolume's optFn1 result. colsim: cvFsOpen then needs one coalesced
# copy fewer on the search base; cvFsGetFileSize the first search's name numbered above its counter.
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cvfs_W57c6b.py")).read())
F11 = V["f11"]
a = SRC.index("static inline void cvfs_AddVolume(")
AV = SRC[a:SRC.index("\n}\n", a) + 3]
AVH = "static inline void cvfs_AddVolume(char *dev, char *path) {\n"
AVT = ("    if (vtbl == NULL) {\n        ret = 0;\n    } else if (vtbl->optFn1 != NULL) {\n        ret = vtbl->optFn1(NULL, 100, 0, 0);\n"
       "    } else {\n        ret = 0;\n    }\n    if (ret == 1) {\n        strcpy(cvfs_vol, path);\n        sprintf(path, \"%s:%s\", name, cvfs_vol);\n    }\n}\n")
NUL = "    if (name == NULL) {\n        name = lbl_805B6148;\n    }\n"
SRCH = ("    n = strlen(name);\n    for (i = 0; i < 32; i++) {\n        if (fn_803AC8DC(name, lbl_805B6154[i].name, n) == 0) {\n"
        "            vtbl = lbl_805B6154[i].vtbl;\n            goto found;\n        }\n    }\n    vtbl = NULL;\nfound:\n")
DECLS = {
 "nvri": "    char *name = dev;\n    CvFsIf *vtbl;\n    s32 ret;\n    u32 i;\n    s32 n;\n",
 "invr": "    u32 i;\n    s32 n;\n    char *name = dev;\n    CvFsIf *vtbl;\n    s32 ret;\n",
 "vrin": "    CvFsIf *vtbl;\n    s32 ret;\n    u32 i;\n    s32 n;\n    char *name = dev;\n",
 "inv": "    u32 i;\n    char *name = dev;\n    CvFsIf *vtbl;\n    s32 ret;\n    s32 n;\n",
 "nivr": "    s32 n;\n    u32 i;\n    char *name = dev;\n    CvFsIf *vtbl;\n    s32 ret;\n",
}
REPL = {}
for k, d in DECLS.items():
    REPL["a_" + k] = [(GD, F11), (AV, AVH + d + NUL + SRCH + AVT)]
# third search written out too (own goto label), sharing i and n
G3 = F11.replace("    if (vtbl == NULL) {\n        cvfs_GetDefDev(d);\n        vtbl = cvfs_SearchDev(d);\n        if (vtbl == NULL) {\n",
                 "    if (vtbl == NULL) {\n        cvfs_GetDefDev(d);\n        n = strlen(d);\n        for (i = 0; i < 32; i++) {\n"
                 "            if (fn_803AC8DC(d, lbl_805B6154[i].name, n) == 0) {\n                vtbl = lbl_805B6154[i].vtbl;\n"
                 "                goto found2;\n            }\n        }\n        vtbl = NULL;\n    found2:\n        if (vtbl == NULL) {\n")
assert G3 != F11
REPL["g3"] = [(GD, G3)]
for k in ("nvri", "invr", "inv"):
    REPL["g3a_" + k] = [(GD, G3), (AV, AVH + DECLS[k] + NUL + SRCH + AVT)]
# AddVolume's result as a conditional expression
AVT2 = AVT.replace("    if (vtbl == NULL) {\n        ret = 0;\n    } else if (vtbl->optFn1 != NULL) {\n        ret = vtbl->optFn1(NULL, 100, 0, 0);\n    } else {\n        ret = 0;\n    }\n",
                   "    if (vtbl == NULL) {\n        ret = 0;\n    } else {\n        ret = (vtbl->optFn1 != NULL) ? vtbl->optFn1(NULL, 100, 0, 0) : 0;\n    }\n")
REPL["r1"] = [(GD, F11), (AV, AV.replace(AVT, AVT2))]
SCORE = ["cvFsGetFileSize", "cvFsOpen"]
