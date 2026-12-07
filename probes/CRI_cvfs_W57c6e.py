# Wave 57 (C6): on top of W57c6d A7 (every top-level register of cvFsGetFileSize and cvFsOpen right),
# the path-copy loop of cvfs_SplitName: retail steps the walked name pointer before the store and the
# counter after it (subf; addi p; stbx; addi j). tools/schedtrace.py: both increments tie in the
# pre-allocation pass and keep their input order (counter first).
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_cvfs_W57c6d.py")).read())
A7 = REPL["A7"]
Z = "'" + chr(92) + "0'"
LOOP = ("    for (j = i; j < 297; j++) {\n        if (fname[j] == Z) {\n            break;\n        }\n"
        "        path[j - i] = fname[j];\n    }\n").replace("Z", Z)
DECL = "    s32 i;\n    s32 j;\n\n    if (fname == NULL) {\n"
V = {
 "p1": ("    s32 i;\n    s32 j;\n    const char *p;\n\n    if (fname == NULL) {\n",
        ("    for (j = i, p = fname + i; j < 297; p++, j++) {\n        if (*p == Z) {\n            break;\n        }\n"
         "        path[j - i] = *p;\n    }\n").replace("Z", Z)),
 "p2": ("    s32 i;\n    s32 j;\n    const char *p;\n\n    if (fname == NULL) {\n",
        ("    for (j = i, p = fname + i; j < 297; j++, p++) {\n        if (*p == Z) {\n            break;\n        }\n"
         "        path[j - i] = *p;\n    }\n").replace("Z", Z)),
 "p3": ("    const char *p;\n    s32 i;\n    s32 j;\n\n    if (fname == NULL) {\n",
        ("    for (j = i, p = fname + i; j < 297; p++, j++) {\n        if (*p == Z) {\n            break;\n        }\n"
         "        path[j - i] = *p;\n    }\n").replace("Z", Z)),
 "p4": ("    s32 i;\n    s32 j;\n    const char *p;\n\n    if (fname == NULL) {\n",
        ("    p = fname + i;\n    for (j = i; j < 297; j++) {\n        if (*p == Z) {\n            break;\n        }\n"
         "        path[j - i] = *p++;\n    }\n").replace("Z", Z)),
 "p5": ("    s32 i;\n    s32 j;\n    const char *p;\n\n    if (fname == NULL) {\n",
        ("    p = &fname[i];\n    for (j = i; j < 297; j++) {\n        if (p[0] == Z) {\n            break;\n        }\n"
         "        path[j - i] = p[0];\n        p++;\n    }\n").replace("Z", Z)),
 "w1": (DECL,
        ("    j = i;\n    while (j < 297) {\n        if (fname[j] == Z) {\n            break;\n        }\n"
         "        path[j - i] = fname[j];\n        j++;\n    }\n").replace("Z", Z)),
}
# the second loop counts on in i, j keeps the path's start
LOOPT = LOOP + "    path[j - i] = Z;\n".replace("Z", Z)
Q1 = ("    j = i;\n    for (; i < 297; i++) {\n        if (fname[i] == Z) {\n            break;\n        }\n"
      "        path[i - j] = fname[i];\n    }\n    path[i - j] = Z;\n").replace("Z", Z)
REPL = {}
for k, (d, l) in V.items():
    REPL[k] = A7 + [(DECL, d), (LOOP, l)]
REPL["q1"] = A7 + [(LOOPT, Q1)]
REPL["q2"] = A7 + [(DECL, "    s32 j;\n    s32 i;\n\n    if (fname == NULL) {\n"), (LOOPT, Q1)]
Q3 = ("    for (j = i; i < 297; i++) {\n        if (fname[i] == Z) {\n            break;\n        }\n"
      "        path[i - j] = fname[i];\n    }\n    path[i - j] = Z;\n").replace("Z", Z)
REPL["q3"] = A7 + [(LOOPT, Q3)]
R = {
 "r2": "    for (j = i; j < 297 && fname[j] != Z; j++) {\n        path[j - i] = fname[j];\n    }\n",
 "r4": "    for (j = i; j < 297; j++) {\n        if (*(fname + j) == Z) {\n            break;\n        }\n        *(path + j - i) = *(fname + j);\n    }\n",
 "r7": "    for (j = i; j < 297; j++) {\n        if (fname[j] == Z) {\n            break;\n        }\n        path[-i + j] = fname[j];\n    }\n",
 "r10": "    for (j = i; j < 297; j++) {\n        if (fname[j] == Z) {\n            break;\n        }\n        (path - i)[j] = fname[j];\n    }\n",
 "r11": "    for (j = i; j < 297; j++) {\n        if (fname[j] == Z) {\n            break;\n        }\n        path[j - i] = fname[j];\n        continue;\n    }\n",
}
for k, v in R.items():
    REPL[k] = A7 + [(LOOP, v.replace("Z", Z))]
S = {
 "s1": ("    s32 i;\n    s32 j;\n    char *q;\n    const char *p;\n\n    if (fname == NULL) {\n",
        "    for (j = i, q = path, p = fname + i; j < 297; p++, j++) {\n        if (*p == Z) {\n            break;\n        }\n        q[j - i] = *p;\n    }\n"),
 "s2": ("    s32 i;\n    s32 j;\n    char *q;\n    const char *p;\n\n    if (fname == NULL) {\n",
        "    q = path;\n    for (j = i, p = fname + i; j < 297; p++, j++) {\n        if (*p == Z) {\n            break;\n        }\n        q[j - i] = *p;\n    }\n"),
 "s3": ("    char *q;\n    s32 i;\n    s32 j;\n    const char *p;\n\n    if (fname == NULL) {\n",
        "    for (j = i, q = path, p = fname + i; j < 297; p++, j++) {\n        if (*p == Z) {\n            break;\n        }\n        q[j - i] = *p;\n    }\n"),
 "s4": ("    s32 i;\n    s32 j;\n    char *q;\n    const char *p;\n\n    if (fname == NULL) {\n",
        "    q = path;\n    p = fname + i;\n    for (j = i; j < 297; j++) {\n        if (*p == Z) {\n            break;\n        }\n        q[j - i] = *p;\n        p++;\n    }\n"),
}
for k, (d, l) in S.items():
    REPL[k] = A7 + [(DECL, d), (LOOP, l.replace("Z", Z))]
REPL["r9"] =A7 + [(DECL, "    s32 i;\n    s32 j;\n    s32 k;\n\n    if (fname == NULL) {\n"),
                   (LOOP, ("    for (j = i; j < 297; j++) {\n        if (fname[j] == Z) {\n            break;\n        }\n"
                           "        k = j - i;\n        path[k] = fname[j];\n    }\n").replace("Z", Z))]
SCORE = ["cvFsGetFileSize", "cvFsOpen"]
