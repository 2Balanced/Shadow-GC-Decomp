"""Wave 45 (t1): fn_80412BFC with the name's neighbours added (MbFind_/MbAlloc_ wrappers): the
last row, the operand order of the size's add of the length (retail add r4,r27,r4)."""
XS = "/* Registers one motion held in memory as a bank of its own, named after the file name of path\n"
SZ = "    int size = 4 - length % 4;\n    size += 0x20;\n    size += length;\n    MotionBank *bank = (MotionBank *)fn_80411134(1, size);\n"
ALTS = {
    "helpers": (XS, ["inline char *MbFind_(const char *s, const char *sub) { return fn_803AC6C0(s, sub); }\n"
                     "inline void *MbAlloc_(int size) { return fn_80411134(1, size); }\n" + XS]),
    "found1": ("    char *found = fn_803AC6C0(path, separator);\n", ["    char *found = MbFind_(path, separator);\n"]),
    "size": (SZ, [
        "    int size = 4 - length % 4;\n    size += 0x20;\n    size += length;\n    MotionBank *bank = (MotionBank *)MbAlloc_(size);\n",
        "    int pad = 4 - length % 4;\n    pad += 0x20;\n    MotionBank *bank = (MotionBank *)MbAlloc_(length + pad);\n",
        "    int pad = 4 - length % 4;\n    pad += 0x20;\n    MotionBank *bank = (MotionBank *)MbAlloc_(pad + length);\n",
        "    int pad = 4 - length % 4;\n    int size = pad + 0x20;\n    size += length;\n    MotionBank *bank = (MotionBank *)MbAlloc_(size);\n",
        "    int pad = 4 - length % 4;\n    int size = 0x20 + pad;\n    size = length + size;\n    MotionBank *bank = (MotionBank *)MbAlloc_(size);\n",
        "    int size = 4 - length % 4;\n    size += 0x20;\n    MotionBank *bank = (MotionBank *)MbAlloc_(length + size);\n",
        "    int size = 4 - length % 4;\n    size += 0x20;\n    MotionBank *bank = (MotionBank *)MbAlloc_(size + length);\n",
        "    int size = 4 - length % 4;\n    size += 0x20;\n    int total = length + size;\n    MotionBank *bank = (MotionBank *)MbAlloc_(total);\n",
        "    int size = 4 - length % 4;\n    size += 0x20;\n    void *memory = fn_80411134(1, length + size);\n    MotionBank *bank = (MotionBank *)memory;\n",
    ]),
}
ALTS_MODE = "cross"
