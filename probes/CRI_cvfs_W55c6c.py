# Wave 55 (C6): cvFsAddDev, the search inside cvfs_AddDevIf (its counter an AddDevIf local
# through a pointer, or the search's own), the ternary free-slot form.
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cvfs_W55c6b.py")).read())
TERN = V["n1"]
CALL = "    cvfs_AddDevIf(name, cvfs_SearchDev(name), cvfs_CallGetIf(getif));\n"
HEAD = "static inline void cvfs_AddDevIf(char *name, CvFsIf *found, CvFsIf *vtbl) {\n    s32 i;\n"
REPL = {}
HEADS = {
 "ki": ("static inline void cvfs_AddDevIf(char *name, CvFsIf *vtbl) {\n    u32 k;\n    CvFsIf *found;\n    s32 i;\n", "    found = cvfs_SearchDevP(name, &k);\n"),
 "ik": ("static inline void cvfs_AddDevIf(char *name, CvFsIf *vtbl) {\n    s32 i;\n    CvFsIf *found;\n    u32 k;\n", "    found = cvfs_SearchDevP(name, &k);\n"),
 "fki": ("static inline void cvfs_AddDevIf(char *name, CvFsIf *vtbl) {\n    CvFsIf *found;\n    u32 k;\n    s32 i;\n", "    found = cvfs_SearchDevP(name, &k);\n"),
 "kif": ("static inline void cvfs_AddDevIf(char *name, CvFsIf *vtbl) {\n    u32 k;\n    s32 i;\n    CvFsIf *found;\n", "    found = cvfs_SearchDevP(name, &k);\n"),
 "own": ("static inline void cvfs_AddDevIf(char *name, CvFsIf *vtbl) {\n    CvFsIf *found;\n    s32 i;\n", "    found = cvfs_SearchDev(name);\n"),
 "own2": ("static inline void cvfs_AddDevIf(char *name, CvFsIf *vtbl) {\n    s32 i;\n    CvFsIf *found;\n", "    found = cvfs_SearchDev(name);\n"),
}
for hk, (h, st) in HEADS.items():
    for tk in ("n1", "if"):
        r = [(S, S + "\n" + SP["a"]), (HEAD, h + st), (CALL, "    cvfs_AddDevIf(name, cvfs_CallGetIf(getif));\n")]
        if tk == "n1":
            r.append((OLD, TERN))
        REPL[hk + "_" + tk] = r
SCORE = ["cvFsAddDev"]
