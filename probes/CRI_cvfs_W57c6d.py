# Wave 57 (C6): on top of W57c6c a_invr (cvfs_GetDevice's first search and cvfs_AddVolume's search written
# out). colsim on cvFsGetFileSize then wants AddVolume's search counter numbered below the third search's
# (cvfs_SearchDev's) counter and result: AddVolume's search shapes.
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cvfs_W57c6c.py")).read())
BASE = REPL["a_invr"]
AVN = BASE[1][1]
V = {}
# A2: counter in a nested block
V["A2"] = AVH + "    char *name = dev;\n    CvFsIf *vtbl;\n    s32 ret;\n    s32 n;\n" + NUL + \
    "    {\n        u32 i;\n" + "".join("    " + l + "\n" for l in SRCH.rstrip("\n").split("\n")) + "        ;\n    }\n" + AVT
# A3: counter and length in a nested block
V["A3"] = AVH + "    char *name = dev;\n    CvFsIf *vtbl;\n    s32 ret;\n" + NUL + \
    "    {\n        u32 i;\n        s32 n;\n" + "".join("    " + l + "\n" for l in SRCH.rstrip("\n").split("\n")) + "        ;\n    }\n" + AVT
# A4: the search as an inline taking the caller's counter by pointer
SDP = ("static inline CvFsIf *cvfs_SearchDevP(const char *name, u32 *pi) {\n    s32 n = strlen(name);\n"
       "    for (*pi = 0; *pi < 32; (*pi)++) {\n        if (fn_803AC8DC(name, lbl_805B6154[*pi].name, n) == 0) {\n"
       "            return lbl_805B6154[*pi].vtbl;\n        }\n    }\n    return NULL;\n}\n\n")
V["A4"] = AVH + "    u32 i;\n    char *name = dev;\n    CvFsIf *vtbl;\n    s32 ret;\n" + NUL + "    vtbl = cvfs_SearchDevP(name, &i);\n" + AVT
# A5: the search inline with the length from AddVolume
SDN = ("static inline CvFsIf *cvfs_SearchDevN(const char *name, s32 n) {\n    u32 i;\n"
       "    for (i = 0; i < 32; i++) {\n        if (fn_803AC8DC(name, lbl_805B6154[i].name, n) == 0) {\n"
       "            return lbl_805B6154[i].vtbl;\n        }\n    }\n    return NULL;\n}\n\n")
V["A5"] = AVH + "    s32 n;\n    char *name = dev;\n    CvFsIf *vtbl;\n    s32 ret;\n" + NUL + "    n = strlen(name);\n    vtbl = cvfs_SearchDevN(name, n);\n" + AVT
# A1: original inline search, name by a conditional expression
V["A1"] = AVH + "    char *name;\n    CvFsIf *vtbl;\n    s32 ret;\n    name = (dev != NULL) ? dev : lbl_805B6148;\n    vtbl = cvfs_SearchDev(name);\n" + AVT
# A6: original inline search (as before f11's AddVolume) - control
V["A6"] = AV
REPL = {}
# A7: the search inline reads the caller's name through a pointer (the name stays AddVolume's node, the
# counter is the nested expansion's)
SDQ = ("static inline CvFsIf *cvfs_SearchDevQ(char **pname) {\n    u32 i;\n    s32 n = strlen(*pname);\n"
       "    for (i = 0; i < 32; i++) {\n        if (fn_803AC8DC(*pname, lbl_805B6154[i].name, n) == 0) {\n"
       "            return lbl_805B6154[i].vtbl;\n        }\n    }\n    return NULL;\n}\n\n")
V["A7"] = AVH + "    char *name = dev;\n    CvFsIf *vtbl;\n    s32 ret;\n" + NUL + "    vtbl = cvfs_SearchDevQ(&name);\n" + AVT
V["A8"] = AVH + "    CvFsIf *vtbl;\n    s32 ret;\n    char *name = dev;\n" + NUL + "    vtbl = cvfs_SearchDevQ(&name);\n" + AVT
for k, v in V.items():
    pre = ""
    if k == "A4":
        pre = SDP
    if k == "A5":
        pre = SDN
    if k in ("A7", "A8"):
        pre = SDQ
    REPL[k] = [(GD, F11), (AV, pre + v)]
SCORE = ["cvFsGetFileSize", "cvFsOpen"]
