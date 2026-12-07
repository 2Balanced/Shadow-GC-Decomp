import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cvfs.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("static inline void cvfs_AddDevIf(")
e = SRC.index("\n}\n", a) + 3
OLDF = SRC[a:e]
CALL = "    cvfs_AddDevIf(name, cvfs_SearchDev(name), cvfs_CallGetIf(getif));\n"
HELP = """static inline CvFsIf *cvfs_PutDev(char *name, CvFsIf *vtbl) {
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

"""
TAIL = """    if (V == NULL) {
        cvfs_Error("cvFsAddDev #3:failed added a device");
        return;
    }
    if (V->entryErrFunc != NULL) {
        V->entryErrFunc((CvFsErrFunc)fn_803C7F50, NULL);
    }
}
"""
def f(sig, pre, expr, var):
    return HELP + "static inline void cvfs_AddDevIf(" + sig + ") {\n" + pre + expr + TAIL.replace("V", var)
SIGS = {"nfv": ("char *name, CvFsIf *found, CvFsIf *vtbl", "name, cvfs_SearchDev(name), cvfs_CallGetIf(getif)"),
        "nvf": ("char *name, CvFsIf *vtbl, CvFsIf *found", "name, cvfs_CallGetIf(getif), cvfs_SearchDev(name)"),
        "vfn": ("CvFsIf *vtbl, CvFsIf *found, char *name", "cvfs_CallGetIf(getif), cvfs_SearchDev(name), name"),
        "fvn": ("CvFsIf *found, CvFsIf *vtbl, char *name", "cvfs_SearchDev(name), cvfs_CallGetIf(getif), name"),
        "fnv": ("CvFsIf *found, char *name, CvFsIf *vtbl", "cvfs_SearchDev(name), name, cvfs_CallGetIf(getif)"),
        "vnf": ("CvFsIf *vtbl, char *name, CvFsIf *found", "cvfs_CallGetIf(getif), name, cvfs_SearchDev(name)"),
}
BOD = {
 "t1": ("", "    vtbl = (found != NULL) ? vtbl : cvfs_PutDev(name, vtbl);\n", "vtbl"),
 "loc": ("    CvFsIf *v;\n", "    v = (found != NULL) ? vtbl : cvfs_PutDev(name, vtbl);\n", "v"),
 "loci": ("", "    CvFsIf *v = (found != NULL) ? vtbl : cvfs_PutDev(name, vtbl);\n", "v"),
}
REPL = {}
for sk, (sig, args) in SIGS.items():
    for bk, (pre, ex, var) in BOD.items():
        REPL[sk + "_" + bk] = [(OLDF, f(sig, pre, ex, var)), (CALL, "    cvfs_AddDevIf(%s);\n" % args)]
SCORE = ["cvFsAddDev"]
GET = "static inline CvFsIf *cvfs_CallGetIf(CvFsGetIf f) {\n    CvFsIf *v = f();\n    return v;\n}\n"
for gk, g in {"noloc": "static inline CvFsIf *cvfs_CallGetIf(CvFsGetIf f) {\n    return f();\n}\n",
              "wr": "static inline CvFsIf *cvfs_CallGetIf(CvFsGetIf f) {\n    CvFsIf *v;\n    v = f();\n    return v;\n}\n",
              "par": "static inline CvFsIf *cvfs_CallGetIf(CvFsGetIf f) {\n    f = (CvFsGetIf)f;\n    return f();\n}\n"}.items():
    for bk, (pre, ex, var) in BOD.items():
        sig, args = SIGS["nfv"]
        REPL["g" + gk + "_" + bk] = [(OLDF, f(sig, pre, ex, var)), (GET, g)]
    REPL["g" + gk + "_direct"] = [(OLDF, f(SIGS["nfv"][0], "", BOD["t1"][1], "vtbl")), (CALL, "    cvfs_AddDevIf(name, cvfs_SearchDev(name), getif());\n")]
