# Wave 55 (C6): cvfs_SplitName's path copy loop: the store ahead of the counter's increment.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cvfs.c"), newline="").read().replace("\r\n", "\n")
OLD = "    for (j = i; j < 297; j++) {\n        if (fname[j] == '\\0') {\n            break;\n        }\n        path[j - i] = fname[j];\n    }\n"
assert OLD in SRC
V = {
 "inc": "    for (j = i; j < 297;) {\n        if (fname[j] == '\\0') {\n            break;\n        }\n        path[j - i] = fname[j];\n        j++;\n    }\n",
 "post": "    for (j = i; j < 297;) {\n        if (fname[j] == '\\0') {\n            break;\n        }\n        path[j - i] = fname[j++];\n    }\n",
 "wh": "    j = i;\n    while (j < 297) {\n        if (fname[j] == '\\0') {\n            break;\n        }\n        path[j - i] = fname[j];\n        j++;\n    }\n",
 "c": "    for (j = i; j < 297; j++) {\n        char c = fname[j];\n        if (c == '\\0') {\n            break;\n        }\n        path[j - i] = c;\n    }\n",
 "ji": "    for (j = i; j < 297; j++) {\n        if (fname[j] == '\\0') {\n            break;\n        }\n        path[-i + j] = fname[j];\n    }\n",
 "pp": "    for (j = i; j < 297; j++) {\n        if (fname[j] == '\\0') {\n            break;\n        }\n        (path - i)[j] = fname[j];\n    }\n",
 "pp2": "    for (j = i; j < 297; j++) {\n        if (fname[j] == '\\0') {\n            break;\n        }\n        *(path + (j - i)) = fname[j];\n    }\n",
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
SCORE = ["cvFsGetFileSize", "cvFsOpen"]
