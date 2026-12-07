# Wave 55 (C6): the device search with its length as a parameter (u32) computed into the callers'
# own locals (numbered with the callers' locals, below the search's nodes).
import os, re
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cvfs.c"), newline="").read().replace("\r\n", "\n")
S = SRC[SRC.index("static inline CvFsIf *cvfs_SearchDev("):]
S = S[:S.index("\n}\n") + 3]
BODY = S[S.index("    for (i = 0;"):]
SU = "static inline CvFsIf *cvfs_SearchDevU(const char *name, u32 n) {\n    u32 i;\n" + BODY
a = SRC.index("static inline void cvfs_AddVolume(")
e = SRC.index("s32 cvFsGetFileSize(")
MID = SRC[a:e]
AV_OLD = "    char *name = dev;\n    CvFsIf *vtbl;\n    s32 ret;\n"
GD_OLD = "    CvFsIf *vtbl;\n    char *d = dev;\n"
AVD = {
 "a1": "    char *name = dev;\n    CvFsIf *vtbl;\n    s32 ret;\n    u32 n;\n",
 "a2": "    u32 n;\n    char *name = dev;\n    CvFsIf *vtbl;\n    s32 ret;\n",
 "a0": None,
}
GDD = {
 "g1": "    CvFsIf *vtbl;\n    char *d = dev;\n    u32 n;\n",
 "g2": "    u32 n;\n    CvFsIf *vtbl;\n    char *d = dev;\n",
 "g3": "    CvFsIf *vtbl;\n    char *d = dev;\n    u32 n1;\n    u32 n2;\n",
 "g4": "    u32 n2;\n    u32 n1;\n    CvFsIf *vtbl;\n    char *d = dev;\n",
}
REPL = {}
for ak, ad in AVD.items():
    for gk, gd in GDD.items():
        m = MID
        av = m[:m.index("static inline CvFsIf *cvfs_GetDevice(")]
        gdv = m[len(av):]
        if ad is None:
            av = av.replace("    vtbl = cvfs_SearchDev(name);\n", "    vtbl = cvfs_SearchDevU(name, strlen(name));\n")
        else:
            av = av.replace(AV_OLD, ad).replace("    vtbl = cvfs_SearchDev(name);\n", "    n = strlen(name);\n    vtbl = cvfs_SearchDevU(name, n);\n")
        gdv = gdv.replace(GD_OLD, gd)
        if gk in ("g3", "g4"):
            gdv = gdv.replace("    vtbl = cvfs_SearchDev(d);\n    if (vtbl == NULL) {\n        cvfs_GetDefDev(d);\n        vtbl = cvfs_SearchDev(d);\n",
                              "    n1 = strlen(d);\n    vtbl = cvfs_SearchDevU(d, n1);\n    if (vtbl == NULL) {\n        cvfs_GetDefDev(d);\n        n2 = strlen(d);\n        vtbl = cvfs_SearchDevU(d, n2);\n")
        else:
            gdv = gdv.replace("    vtbl = cvfs_SearchDev(d);\n", "    n = strlen(d);\n    vtbl = cvfs_SearchDevU(d, n);\n")
        assert "cvfs_SearchDev(" not in av + gdv, (ak, gk)
        REPL[ak + gk] = [(S, S + "\n" + SU), (MID, av + gdv)]
SCORE = ["cvFsGetFileSize", "cvFsOpen", "cvFsAddDev"]
