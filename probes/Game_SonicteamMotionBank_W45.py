"""Wave 45 (t1): fn_80412BFC: retail colours the bare name first, ahead of the parameters that
have 19+ neighbours, so it must have 19+ itself: values that cost no code but live during the
name's range (inline wrappers' results, a void * copy of the allocation, the length's terms)."""
XS = "/* Registers one motion held in memory as a bank of its own, named after the file name of path\n"
ALTS = {
    "helpers": (XS, ["inline char *MbFind_(const char *s, const char *sub) { return fn_803AC6C0(s, sub); }\n"
                     "inline int MbLen_(const char *s) { return strlen(s); }\n"
                     "inline void *MbAlloc_(int size) { return fn_80411134(1, size); }\n" + XS]),
    "found1": ("    char *found = fn_803AC6C0(path, separator);\n", ["    char *found = MbFind_(path, separator);\n"]),
    "found2": ("        found = fn_803AC6C0(name, separator);\n", ["        found = MbFind_(name, separator);\n"]),
    "dot": ("    char *dot = fn_803AC6C0(name, \".\");\n", ["    char *dot = MbFind_(name, \".\");\n"]),
    "slen": ("        name = found + strlen(separator);\n", ["        name = found + MbLen_(separator);\n"]),
    "bank": ("    MotionBank *bank = (MotionBank *)fn_80411134(1, size);\n",
             ["    void *memory = fn_80411134(1, size);\n    MotionBank *bank = (MotionBank *)memory;\n",
              "    MotionBank *bank = (MotionBank *)MbAlloc_(size);\n"]),
}
ALTS_MODE = "cross"
ALTS["sum"] = ("    size += length;\n", ["    size = length + size;\n", "    size = size + length;\n"])
ALTS["sizet"] = ("    int size = 4 - length % 4;\n", ["    u32 size = 4 - length % 4;\n", "    int size;\n    size = 4 - length % 4;\n"])
ALTS["add20"] = ("    size += 0x20;\n", ["    size = size + 0x20;\n", "    size = 0x20 + size;\n"])
ALTS["sizet"] = ("    int size = 4 - length % 4;\n", ["    size = 4 - length % 4;\n"])
ALTS["lendecl"] = ("    int length;\n", ["    int size;\n    int length;\n", "    int length;\n    int size;\n"])
ALTS["sizet"] = ("    int size = 4 - length % 4;\n", ["    u32 size = 4 - length % 4;\n", "    s32 size = 4 - length % 4;\n", "    int size = 4 - (length % 4);\n", "    int size = -(length % 4) + 4;\n"])
ALTS["lendecl"] = ("    int length;\n", ["    u32 length;\n", "    s32 length;\n"])
ALTS["sum"] = ("    size += length;\n", ["    size = length + size;\n", "    size = size + length;\n", "    size += (int)length;\n"])
ALTS["add20"] = ("    size += 0x20;\n", ["    size += 0x20u;\n", "    size += sizeof(MotionBank) + sizeof(MotionBankRecord);\n"])
