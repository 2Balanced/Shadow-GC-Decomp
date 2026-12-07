# Wave 55 (C6): cvFsOpen, the allocator's result as a block-scoped const local copied into the handle.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cvfs.c"), newline="").read().replace("\r\n", "\n")
CALL = "    hn = cvfs_AllocHn();\n    if (hn == NULL) {\n        cvfs_Error(\"cvFsOpen #3:failed handle alloced\");\n        return NULL;\n    }\n"
assert CALL in SRC
V = {
 "b1": "    {\n        CvFsHn *const h = cvfs_AllocHn();\n        hn = h;\n        if (h == NULL) {\n            cvfs_Error(\"cvFsOpen #3:failed handle alloced\");\n            return NULL;\n        }\n    }\n",
 "b2": "    {\n        CvFsHn *const h = cvfs_AllocHn();\n        if (h == NULL) {\n            cvfs_Error(\"cvFsOpen #3:failed handle alloced\");\n            return NULL;\n        }\n        hn = h;\n    }\n",
 "b3": "    {\n        CvFsHn *h = cvfs_AllocHn();\n        hn = h;\n        if (h == NULL) {\n            cvfs_Error(\"cvFsOpen #3:failed handle alloced\");\n            return NULL;\n        }\n    }\n",
 "b4": "    hn = cvfs_AllocHn();\n    if (cvfs_AllocHnOk(hn) == NULL) {\n        cvfs_Error(\"cvFsOpen #3:failed handle alloced\");\n        return NULL;\n    }\n",
 "b5": "    if ((hn = cvfs_AllocHn()) == NULL) {\n        cvfs_Error(\"cvFsOpen #3:failed handle alloced\");\n        return NULL;\n    }\n",
 "b6": "    hn = (CvFsHn *)cvfs_AllocHnV();\n    if (hn == NULL) {\n        cvfs_Error(\"cvFsOpen #3:failed handle alloced\");\n        return NULL;\n    }\n",
}
AN = "CvFsHn *cvFsOpen(const char *fname, void *dir, s32 rw) {\n"
X = {
 "b4": "static inline CvFsHn *cvfs_AllocHnOk(CvFsHn *h) {\n    return h;\n}\n\n",
 "b6": "static inline void *cvfs_AllocHnV(void) {\n    s32 i;\n    for (i = 0; i < 40; i++) {\n        if (cvfs_hn[i].fh == NULL) {\n            break;\n        }\n    }\n    if (i == 40) {\n        return NULL;\n    }\n    return &cvfs_hn[i];\n}\n\n",
}
REPL = {}
for k, v in V.items():
    r = [(CALL, v)]
    if k in X:
        r.append((AN, X[k] + AN))
    REPL[k] = r
SCORE = ["cvFsOpen"]
