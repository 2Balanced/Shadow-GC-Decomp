# Wave 55 (C6): on top of W55c6i (u32 length in the GetDevice/AddVolume searches), the length's
# declaration place and kind.
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cvfs_W55c6i.py")).read())
HEAD = "static inline CvFsIf *cvfs_SearchDevU(const char *name) {\n    u32 i;\n    u32 n = strlen(name);\n"
BODY = SU[len(HEAD):]
MIDU = MID.replace("cvfs_SearchDev(", "cvfs_SearchDevU(")
V = {
 "nf": (HEAD.replace("    u32 i;\n    u32 n = strlen(name);\n", "    u32 n = strlen(name);\n    u32 i;\n"), None),
 "nfs": (HEAD.replace("    u32 i;\n    u32 n = strlen(name);\n", "    u32 n;\n    u32 i;\n    n = strlen(name);\n"), None),
 "par": ("static inline CvFsIf *cvfs_SearchDevU(const char *name, u32 n) {\n    u32 i;\n", "strlen"),
 "pari": ("static inline CvFsIf *cvfs_SearchDevU(const char *name, s32 n) {\n    u32 i;\n", "strlen"),
 "sp": ("static inline CvFsIf *cvfs_SearchDevU(const char *name) {\n    u32 i;\n    u32 n;\n    n = strlen(name);\n", None),
}
REPL = {}
for k, (h, mode) in V.items():
    fn = h + BODY
    m = MIDU
    if mode == "strlen":
        import re
        m = re.sub(r"cvfs_SearchDevU\((\w+)\)", r"cvfs_SearchDevU(\1, strlen(\1))", m)
    REPL[k] = [(S, S + "\n" + fn), (MID, m)]
SCORE = ["cvFsGetFileSize", "cvFsOpen", "cvFsAddDev"]
