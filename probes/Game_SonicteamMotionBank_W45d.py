"""Wave 45 (t1): fn_80412BFC, spellings around `size = length + size` without reassociation."""
XS = "/* Registers one motion held in memory as a bank of its own, named after the file name of path\n"
SZ = "    int size = 4 - length % 4;\n    size += 0x20;\n    size += length;\n    MotionBank *bank = (MotionBank *)fn_80411134(1, size);\n"
T = "    MotionBank *bank = (MotionBank *)MbAlloc_(size);\n"
ALTS = {
    "helpers": (XS, ["inline char *MbFind_(const char *s, const char *sub) { return fn_803AC6C0(s, sub); }\n"
                     "inline void *MbAlloc_(int size) { return fn_80411134(1, size); }\n" + XS]),
    "found1": ("    char *found = fn_803AC6C0(path, separator);\n", ["    char *found = MbFind_(path, separator);\n"]),
    "size": (SZ, [
        "    int size = 4 - length % 4;\n    size = 0x20 + size;\n    size = length + size;\n" + T,
        "    int size = 4 - length % 4;\n    size = size + 0x20;\n    size = length + size;\n" + T,
        "    int pad = 4 - length % 4;\n    int size = pad + 0x20;\n    size = length + size;\n" + T,
        "    int pad = 4 - length % 4;\n    int size = 0x20 + pad;\n    size = length + size;\n" + T,
        "    int pad = 4 - length % 4;\n    int size;\n    size = 0x20 + pad;\n    size = length + size;\n" + T,
        "    int size;\n    int pad = 4 - length % 4;\n    size = 0x20 + pad;\n    size = length + size;\n" + T,
        "    int pad = 4 - length % 4;\n    int size = 0x20 + pad;\n    size += length;\n" + T,
        "    int pad = 4 - length % 4;\n    pad = 0x20 + pad;\n    pad = length + pad;\n    MotionBank *bank = (MotionBank *)MbAlloc_(pad);\n",
        "    int size = 4 - length % 4;\n    size += 0x20;\n    size = length + size;\n" + T,
        "    int size = 0x20;\n    size += 4 - length % 4;\n    size = length + size;\n" + T,
        "    int size = 4 - length % 4 + 0x20;\n    size = length + size;\n" + T,
    ]),
}
ALTS_MODE = "cross"
