# Wave 55 (C6): cvFsOpen, the handle allocator's result kept apart from the caller's handle
# (retail: cmplwi r3,0; mr r30,r3) and the error-load ahead of the freeing stores.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cvfs.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("static inline CvFsHn *cvfs_AllocHn(void) {")
e = SRC.index("\n}\n", a) + 3
OLDA = SRC[a:e]
LOOP = "    for (i = 0; i < 40; i++) {\n        if (cvfs_hn[i].fh == NULL) {\n            break;\n        }\n    }\n"
ALLOC = {
 "ret2": "static inline CvFsHn *cvfs_AllocHn(void) {\n    CvFsHn *hn;\n    s32 i;\n" + LOOP + "    hn = &cvfs_hn[i];\n    if (i == 40) {\n        return NULL;\n    }\n    return hn;\n}\n",
 "tern": "static inline CvFsHn *cvfs_AllocHn(void) {\n    CvFsHn *hn;\n    s32 i;\n" + LOOP + "    hn = &cvfs_hn[i];\n    return (i == 40) ? NULL : hn;\n}\n",
 "nol": "static inline CvFsHn *cvfs_AllocHn(void) {\n    s32 i;\n" + LOOP + "    if (i == 40) {\n        return NULL;\n    }\n    return &cvfs_hn[i];\n}\n",
 "ih": "static inline CvFsHn *cvfs_AllocHn(void) {\n    s32 i;\n    CvFsHn *hn;\n" + LOOP + "    hn = &cvfs_hn[i];\n    if (i == 40) {\n        hn = NULL;\n    }\n    return hn;\n}\n",
}
CALL = "    hn = cvfs_AllocHn();\n    if (hn == NULL) {\n"
CALLS = {
 "s": CALL,
 "a": "    if ((hn = cvfs_AllocHn()) == NULL) {\n",
}
OPEN = "CvFsHn *cvFsOpen(const char *fname, void *dir, s32 rw) {\n"
END = "    return hn;\n}\n"
oa = SRC.index(OPEN)
oe = SRC.index(END, oa) + len(END)
PR = {
 "": ("", ""),
 "pa": ("#pragma opt_pointer_analysis on\n", "#pragma opt_pointer_analysis reset\n"),
}
REPL = {}
for ak, al in ALLOC.items():
    for ck, c in CALLS.items():
        for pk, (p0, p1) in PR.items():
            r = [(OLDA, al), (CALL, c)]
            if pk:
                r.append((SRC[oa:oe], p0 + SRC[oa:oe] + p1))
            REPL[ak + ck + pk] = r
REPL["pa_only"] = [(SRC[oa:oe], PR["pa"][0] + SRC[oa:oe] + PR["pa"][1])]
SCORE = ["cvFsOpen"]
