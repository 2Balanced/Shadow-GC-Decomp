"""Wave 45 (t1): fn_80412BFC, the size's last add: types of length and size and the add's form."""
XS = "/* Registers one motion held in memory as a bank of its own, named after the file name of path\n"
ALTS = {
    "helpers": (XS, ["inline char *MbFind_(const char *s, const char *sub) { return fn_803AC6C0(s, sub); }\n"
                     "inline void *MbAlloc_(int size) { return fn_80411134(1, size); }\n" + XS]),
    "found1": ("    char *found = fn_803AC6C0(path, separator);\n", ["    char *found = MbFind_(path, separator);\n"]),
    "bank": ("    MotionBank *bank = (MotionBank *)fn_80411134(1, size);\n", ["    MotionBank *bank = (MotionBank *)MbAlloc_(size);\n"]),
    "lt": ("    int length;\n", ["    u32 length;\n", "    s16 length;\n", "    u16 length;\n"]),
    "st": ("    int size = 4 - length % 4;\n", ["    u32 size = 4 - length % 4;\n"]),
    "sum": ("    size += length;\n", ["    size = length + size;\n", "    size += (u32)length;\n", "    size = (u32)length + size;\n"]),
}
ALTS_MODE = "cross"
