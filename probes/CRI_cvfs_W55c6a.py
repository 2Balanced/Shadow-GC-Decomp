# Wave 55 (C6): cvFsAddDev's free-slot branch as a conditional expression without a PutDev
# parameter (so the interface table's coalesced group is not numbered by a later expansion).
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cvfs.c"), newline="").read().replace("\r\n", "\n")
OLD = """    if (found == NULL) {
        i = cvfs_FreeDev();
        if (i == 32) {
            vtbl = NULL;
        } else {
            lbl_805B6154[i].vtbl = vtbl;
            memcpy(lbl_805B6154[i].name, name, strlen(name) + 1);
        }
    }
"""
SET = "(lbl_805B6154[i].vtbl = vtbl, memcpy(lbl_805B6154[i].name, name, strlen(name) + 1), vtbl)"
V = {
 "n1": "    vtbl = (found != NULL) ? vtbl : ((i = cvfs_FreeDev()) == 32) ? NULL : " + SET + ";\n",
 "n2": "    vtbl = (found != NULL) ? vtbl : (i = cvfs_FreeDev(), (i == 32) ? NULL : " + SET + ");\n",
 "n3": "    vtbl = (found == NULL) ? (((i = cvfs_FreeDev()) == 32) ? NULL : " + SET + ") : vtbl;\n",
 "n4": "    if (found != NULL) {\n        vtbl = vtbl;\n    } else {\n        i = cvfs_FreeDev();\n        vtbl = (i == 32) ? NULL : " + SET + ";\n    }\n",
 "n5": "    if (found == NULL) {\n        i = cvfs_FreeDev();\n        vtbl = (i == 32) ? NULL : " + SET + ";\n    }\n",
 "n6": "    (found != NULL) ? 0 : (((i = cvfs_FreeDev()) == 32) ? (vtbl = NULL, 0) : (lbl_805B6154[i].vtbl = vtbl, memcpy(lbl_805B6154[i].name, name, strlen(name) + 1), 0));\n",
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
SCORE = ["cvFsAddDev"]
