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
INNER = OLD[OLD.index("        i = "):OLD.rindex("    }\n")]
V = {
 "sw_ud": "    switch ((u32)found) {\n    case 0:\n" + INNER + "        break;\n    default:\n        break;\n    }\n",
 "sw_ui": "    switch ((unsigned int)found) {\n    case 0:\n" + INNER + "        break;\n    }\n",
 "sw_ptrdiff": "    switch ((u32)found != 0) {\n    case 0:\n" + INNER + "        break;\n    }\n",
 "sw_us": "    switch ((u16)(u32)found) {\n    case 0:\n" + INNER + "        break;\n    }\n",
 "sw_ne": "    switch (found != NULL) {\n    case 0:\n" + INNER + "        break;\n    }\n",
 "sw_eq": "    switch (found == NULL) {\n    case 1:\n" + INNER + "        break;\n    }\n",
 "sw_eq0": "    switch (found == NULL) {\n    case 0:\n        break;\n    default:\n" + INNER + "        break;\n    }\n",
 "sw_uc": "    switch ((u32)found) {\n    case 0U:\n" + INNER + "        break;\n    }\n",
 "sw_u": "    switch ((u32)found) {\n    case 0:\n" + INNER + "        break;\n    }\n",
 "sw_ul": "    switch ((unsigned long)found) {\n    case 0:\n" + INNER + "        break;\n    }\n",
 "switch": "    switch ((int)found) {\n    case 0:\n" + INNER + "        break;\n    }\n",
 "switch_def": "    switch ((int)found) {\n    case 0:\n" + INNER + "        break;\n    default:\n        break;\n    }\n",
 "for_brk": "    for (; found == NULL;) {\n" + INNER + "        break;\n    }\n",
 "while_brk": "    while (found == NULL) {\n" + INNER + "        break;\n    }\n",
 "else_goto": "    if (found == NULL) {\n" + INNER + "    } else {\n        goto have;\n    }\nhave:\n",
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
ANCH = "/* Enters `vtbl` under `name`"
HELP = """static inline CvFsIf *cvfs_PutDev(char *name, CvFsIf *vtbl) {
    s32 i;
    i = cvfs_FreeDev();
    if (i == 32) {
        vtbl = NULL;
    } else {
        lbl_805B6154[i].vtbl = vtbl;
        memcpy(lbl_805B6154[i].name, name, strlen(name) + 1);
    }
    return vtbl;
}

static inline void cvfs_PutDevP(char *name, CvFsIf **pvtbl) {
    s32 i;
    i = cvfs_FreeDev();
    if (i == 32) {
        *pvtbl = NULL;
    } else {
        lbl_805B6154[i].vtbl = *pvtbl;
        memcpy(lbl_805B6154[i].name, name, strlen(name) + 1);
    }
}

"""
for k, v in {
    "t1": "    vtbl = (found != NULL) ? vtbl : cvfs_PutDev(name, vtbl);\n",
    "t2": "    vtbl = (found == NULL) ? cvfs_PutDev(name, vtbl) : vtbl;\n",
    "t3": "    (found != NULL) ? (void)0 : cvfs_PutDevP(name, &vtbl);\n",
    "t4": "    (found == NULL) ? cvfs_PutDevP(name, &vtbl) : (void)0;\n",
    "t5": "    if (found == NULL) {\n        vtbl = cvfs_PutDev(name, vtbl);\n    }\n",
}.items():
    REPL[k] = [(OLD, v), (ANCH, HELP + ANCH)]
SCORE = ["cvFsAddDev"]
