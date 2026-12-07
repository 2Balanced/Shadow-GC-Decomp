# Wave 55 (C6): a u32 length in the searches of cvfs_AddVolume/cvfs_GetDevice only (cvFsAddDev
# keeps the s32 one): one coalesced copy fewer per search for the table address and the device.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cvfs.c"), newline="").read().replace("\r\n", "\n")
S = SRC[SRC.index("static inline CvFsIf *cvfs_SearchDev("):]
S = S[:S.index("\n}\n") + 3]
SU = S.replace("cvfs_SearchDev(", "cvfs_SearchDevU(").replace("    s32 n = strlen(name);\n", "    u32 n = strlen(name);\n")
a = SRC.index("static inline void cvfs_AddVolume(")
e = SRC.index("s32 cvFsGetFileSize(")
MID = SRC[a:e]
BASE = [(S, S + "\n" + SU), (MID, MID.replace("cvfs_SearchDev(", "cvfs_SearchDevU("))]
REPL = {"u2": BASE}
SCORE = ["cvFsGetFileSize", "cvFsOpen", "cvFsAddDev"]
