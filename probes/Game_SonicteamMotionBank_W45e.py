"""Wave 45 (t1): fn_80412BFC, the length as an inline function's result or local."""
XS = "/* Registers one motion held in memory as a bank of its own, named after the file name of path\n"
LEN = """    char *dot = fn_803AC6C0(name, ".");
    int length;
    if (dot != 0) {
        length = dot - name + 1;
    } else {
        length = strlen(name) + 1;
    }
"""
ALTS = {
    "helpers": (XS, ["inline char *MbFind_(const char *s, const char *sub) { return fn_803AC6C0(s, sub); }\n"
                     "inline void *MbAlloc_(int size) { return fn_80411134(1, size); }\n"
                     "inline int MbLength_(const char *name, const char *dot) {\n    if (dot != 0) {\n        return dot - name + 1;\n    }\n    return strlen(name) + 1;\n}\n"
                     "inline int MbLength2_(const char *name, const char *dot) {\n    int length;\n    if (dot != 0) {\n        length = dot - name + 1;\n    } else {\n        length = strlen(name) + 1;\n    }\n    return length;\n}\n"
                     "inline int MbLength3_(const char *name) {\n    char *dot = fn_803AC6C0(name, \".\");\n    int length;\n    if (dot != 0) {\n        length = dot - name + 1;\n    } else {\n        length = strlen(name) + 1;\n    }\n    return length;\n}\n"
                     + XS]),
    "found1": ("    char *found = fn_803AC6C0(path, separator);\n", ["    char *found = MbFind_(path, separator);\n"]),
    "bank": ("    MotionBank *bank = (MotionBank *)fn_80411134(1, size);\n", ["    MotionBank *bank = (MotionBank *)MbAlloc_(size);\n"]),
    "len": (LEN, ['    char *dot = fn_803AC6C0(name, ".");\n    int length = MbLength_(name, dot);\n',
                  '    char *dot = fn_803AC6C0(name, ".");\n    int length = MbLength2_(name, dot);\n',
                  '    int length = MbLength3_(name);\n',
                  '    char *dot = fn_803AC6C0(name, ".");\n    int length = dot != 0 ? dot - name + 1 : strlen(name) + 1;\n']),
}
ALTS_MODE = "cross"
