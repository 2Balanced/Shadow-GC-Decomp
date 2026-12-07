# Wave 55 (C6): cvfs_SearchDev's length: its type and copies (each search's strlen result is two
# coalesced copies that the table address and the device pointer count as neighbours).
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cvfs.c"), newline="").read().replace("\r\n", "\n")
OLD = "static inline CvFsIf *cvfs_SearchDev(const char *name) {\n    u32 i;\n    s32 n = strlen(name);\n"
V = {
 "u": "static inline CvFsIf *cvfs_SearchDev(const char *name) {\n    u32 i;\n    u32 n = strlen(name);\n",
 "uf": "static inline CvFsIf *cvfs_SearchDev(const char *name) {\n    u32 n = strlen(name);\n    u32 i;\n",
 "sf": "static inline CvFsIf *cvfs_SearchDev(const char *name) {\n    s32 n = strlen(name);\n    u32 i;\n",
 "c": "static inline CvFsIf *cvfs_SearchDev(const char *name) {\n    u32 i;\n    s32 n = (s32)strlen(name);\n",
 "i": "static inline CvFsIf *cvfs_SearchDev(const char *name) {\n    u32 i;\n    int n = strlen(name);\n",
 "sz": "static inline CvFsIf *cvfs_SearchDev(const char *name) {\n    u32 i;\n    size_t n = strlen(name);\n",
 "si": "static inline CvFsIf *cvfs_SearchDev(const char *name) {\n    s32 i;\n    s32 n = strlen(name);\n",
 "ui": "static inline CvFsIf *cvfs_SearchDev(const char *name) {\n    s32 i;\n    u32 n = strlen(name);\n",
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
SCORE = ["cvFsGetFileSize", "cvFsOpen", "cvFsAddDev"]
