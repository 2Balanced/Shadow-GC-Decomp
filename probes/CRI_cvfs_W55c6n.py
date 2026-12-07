# Wave 55 (C6): cvfs_SplitName's path copy loop: unsigned/explicit char types (a deleted-later extsb takes retail's addi slot).
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cvfs.c"), newline="").read().replace("\r\n", "\n")
OLD = "    for (j = i; j < 297; j++) {\n        if (fname[j] == '\\0') {\n            break;\n        }\n        path[j - i] = fname[j];\n    }\n"
assert OLD in SRC
V = {
 'u8': "    for (j = i; j < 297; j++) {\n        if (fname[j] == '\\0') {\n            break;\n        }\n        ((u8 *)path)[j - i] = ((const u8 *)fname)[j];\n    }\n",
 'u8b': "    for (j = i; j < 297; j++) {\n        if (((const u8 *)fname)[j] == '\\0') {\n            break;\n        }\n        ((u8 *)path)[j - i] = ((const u8 *)fname)[j];\n    }\n",
 's8': "    for (j = i; j < 297; j++) {\n        if (fname[j] == '\\0') {\n            break;\n        }\n        path[j - i] = (s8)fname[j];\n    }\n",
 'cu': "    for (j = i; j < 297; j++) {\n        u8 c = fname[j];\n        if (c == '\\0') {\n            break;\n        }\n        path[j - i] = c;\n    }\n",
 'ci': "    for (j = i; j < 297; j++) {\n        s32 c = fname[j];\n        if (c == '\\0') {\n            break;\n        }\n        path[j - i] = c;\n    }\n",
 'n0': '    for (j = i; j < 297; j++) {\n        if (!fname[j]) {\n            break;\n        }\n        path[j - i] = fname[j];\n    }\n',
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
SCORE = ["cvFsGetFileSize", "cvFsOpen"]
