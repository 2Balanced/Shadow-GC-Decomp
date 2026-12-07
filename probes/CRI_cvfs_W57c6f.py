# Wave 57 (C6): cvfs.c matches (W57c6e s2 kept). Simpler spellings of the same graph: GetDevice's first
# search through the by-pointer search instead of the written-out loop, the by-pointer search everywhere,
# and the path-copy loop's pointers.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cvfs.c"), newline="").read().replace("\r\n", "\n")
Z = "'" + chr(92) + "0'"
GD1 = ("    CvFsIf *vtbl;\n    char *d = dev;\n    u32 i;\n    s32 n;\n")
SRCH2 = ("    n = strlen(d);\n    for (i = 0; i < 32; i++) {\n        if (fn_803AC8DC(d, lbl_805B6154[i].name, n) == 0) {\n"
         "            vtbl = lbl_805B6154[i].vtbl;\n            goto found;\n        }\n    }\n    vtbl = NULL;\nfound:\n")
assert SRCH2 in SRC and GD1 in SRC
THIRD = "        vtbl = cvfs_SearchDev(d);\n"
ADDDEV = "    cvfs_AddDevIf(name, cvfs_SearchDev(name), cvfs_CallGetIf(getif));\n"
REPL = {
 "F1": [(GD1, "    CvFsIf *vtbl;\n    char *d = dev;\n"), (SRCH2, "    vtbl = cvfs_SearchDevQ(&d);\n")],
 "F2": [(GD1, "    CvFsIf *vtbl;\n    char *d = dev;\n"), (SRCH2, "    vtbl = cvfs_SearchDevQ(&d);\n"), (THIRD, "        vtbl = cvfs_SearchDevQ(&d);\n")],
 "F2b": [(SRCH2, SRCH2), (THIRD, "        vtbl = cvfs_SearchDevQ(&d);\n")],
 "F3": [(GD1, "    CvFsIf *vtbl;\n    char *d = dev;\n"), (SRCH2, "    vtbl = cvfs_SearchDevQ(&d);\n"), (THIRD, "        vtbl = cvfs_SearchDevQ(&d);\n"),
        (ADDDEV, "    cvfs_AddDevIf(name, cvfs_SearchDevQ(&name), cvfs_CallGetIf(getif));\n")],
 "F5": [(ADDDEV, "    cvfs_AddDevIf(name, cvfs_SearchDevQ(&name), cvfs_CallGetIf(getif));\n")],
}
L0 = ("    q = path;\n    for (j = i, p = fname + i; j < 297; p++, j++) {\n")
assert L0 in SRC
REPL["L1"] = [(L0, "    q = path;\n    for (j = i, p = &fname[i]; j < 297; p++, j++) {\n")]
REPL["L2"] = [(L0, "    q = path;\n    for (p = fname + i, j = i; j < 297; p++, j++) {\n")]
REPL["L3"] = [(L0, "    for (j = i, q = path, p = fname + i; j < 297; p++, j++) {\n")]
REPL["L4"] = [(L0, "    p = fname + i;\n    q = path;\n    for (j = i; j < 297; p++, j++) {\n")]
SCORE = ["cvFsGetFileSize", "cvFsOpen", "cvFsAddDev"]
