"""Wave 45 (t1): fn_80412BFC as applied (propagation off, size = length + size, the first search
and the allocation through inline wrappers): which of the wrappers are needed."""
ALTS = {
    "found1": ("    char *found = MbFind_(path, separator);\n", ["    char *found = fn_803AC6C0(path, separator);\n"]),
    "bank": ("    MotionBank *bank = (MotionBank *)MbAlloc_(size);\n", ["    MotionBank *bank = (MotionBank *)fn_80411134(1, size);\n"]),
    "sum": ("    size = length + size;\n", ["    size += length;\n"]),
}
ALTS_MODE = "cross"
