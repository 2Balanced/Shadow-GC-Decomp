O = """static inline CvFsIf *cvfs_SearchDev(const char *name) {
    u32 i;
    s32 n = strlen(name);
    for (i = 0; i < 32; i++) {
        if (fn_803AC8DC(name, lbl_805B6154[i].name, n) == 0) {
            return lbl_805B6154[i].vtbl;
        }
    }
    return NULL;
}
"""
V = {
"n1": """static inline CvFsIf *cvfs_SearchDev(const char *name) {
    u32 i;
    s32 n = strlen(name);
    CvFsIf *vtbl = NULL;
    for (i = 0; i < 32; i++) {
        if (fn_803AC8DC(name, lbl_805B6154[i].name, n) == 0) {
            vtbl = lbl_805B6154[i].vtbl;
            break;
        }
    }
    return vtbl;
}
""",
"n2": """static inline CvFsIf *cvfs_SearchDev(const char *name) {
    u32 i;
    s32 n = strlen(name);
    for (i = 0; i < 32; i++) {
        if (fn_803AC8DC(name, lbl_805B6154[i].name, n) == 0) {
            break;
        }
    }
    if (i == 32) {
        return NULL;
    }
    return lbl_805B6154[i].vtbl;
}
""",
"n3": """static inline CvFsIf *cvfs_SearchDev(const char *name) {
    u32 i;
    s32 n = strlen(name);
    for (i = 0; i < 32; i++) {
        if (fn_803AC8DC(name, lbl_805B6154[i].name, n) == 0) {
            return lbl_805B6154[i].vtbl;
        }
    }
    return 0;
}
""",
"n4": """static inline CvFsIf *cvfs_SearchDev(const char *name) {
    u32 i;
    s32 n = strlen(name);
    for (i = 0; i < 32; i++) {
        if (fn_803AC8DC(name, lbl_805B6154[i].name, n) == 0) {
            return lbl_805B6154[i].vtbl;
        }
    }
    return (CvFsIf *)NULL;
}
""",
"n5": """static inline CvFsIf *cvfs_SearchDev(const char *name) {
    u32 i;
    s32 n = strlen(name);
    for (i = 0; i < 32; i++) {
        if (!fn_803AC8DC(name, lbl_805B6154[i].name, n)) {
            return lbl_805B6154[i].vtbl;
        }
    }
    return NULL;
}
""",
}
REPL = {k: [(O, v)] for k, v in V.items()}
SCORE = ["cvFsAddDev", "cvFsGetFileSize", "cvFsOpen"]
