# Wave 55 (C6): cvFsAddDev, the free-slot branch as an if/else whose then-arm is a copy between two
# variables (coalesced after the branch optimisation, as a conditional expression's arm is).
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cvfs.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("static inline void cvfs_AddDevIf(")
e = SRC.index("\n}\n", a) + 3
OLDF = SRC[a:e]
TAIL = OLDF[OLDF.index("    if (vtbl == NULL) {"):]
SET = "            lbl_805B6154[i].vtbl = v;\n            memcpy(lbl_805B6154[i].name, name, strlen(name) + 1);\n"
ARMS = {
 "a": "    if (found != NULL) {\n        vtbl = v;\n    } else {\n        i = cvfs_FreeDev();\n        if (i == 32) {\n            vtbl = NULL;\n        } else {\n" + SET + "            vtbl = v;\n        }\n    }\n",
 "b": "    if (found == NULL) {\n        i = cvfs_FreeDev();\n        if (i == 32) {\n            vtbl = NULL;\n        } else {\n" + SET + "            vtbl = v;\n        }\n    } else {\n        vtbl = v;\n    }\n",
 "c": "    if (found != NULL) {\n        vtbl = v;\n    } else {\n        i = cvfs_FreeDev();\n        vtbl = NULL;\n        if (i != 32) {\n" + SET + "            vtbl = v;\n        }\n    }\n",
}
DECLS = {
 "vi": "    CvFsIf *vtbl;\n    s32 i;\n",
 "iv": "    s32 i;\n    CvFsIf *vtbl;\n",
}
REPL = {}
for ak, arm in ARMS.items():
    for dk, d in DECLS.items():
        for pk, params in (("p", "char *name, CvFsIf *found, CvFsIf *v"),):
            f = "static inline void cvfs_AddDevIf(" + params + ") {\n" + d + arm + TAIL
            REPL[ak + dk + pk] = [(OLDF, f)]
SCORE = ["cvFsAddDev"]
