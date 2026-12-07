# Wave 57 (C6): per-function optimization_level (wave 56 C5's lever) on cvFsGetFileSize and cvFsOpen.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cvfs.c"), newline="").read().replace("\r\n", "\n")
GA = "s32 cvFsGetFileSize(const char *fname) {\n"
GE = "    cvfs_Error(\"cvFsGetFileSize #4:vtbl error\");\n    return 0;\n}\n"
OA = "CvFsHn *cvFsOpen(const char *fname, void *dir, s32 rw) {\n"
OE = "        cvfs_Error(\"cvFsOpen #6:open failed\");\n        return NULL;\n    }\n    return hn;\n}\n"
REPL = {}
for lv in ("0", "1", "2", "3"):
    pre = "#pragma optimization_level %s\n" % lv
    post = "#pragma optimization_level reset\n"
    REPL["g" + lv] = [(GA, pre + GA), (GE, GE + post)]
    REPL["o" + lv] = [(OA, pre + OA), (OE, OE + post)]
SCORE = ["cvFsGetFileSize", "cvFsOpen"]
