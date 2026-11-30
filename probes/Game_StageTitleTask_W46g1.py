"""Wave 46 (g1): Load. alloctrace: this has 29 neighbours and is set aside (coloured first, r31);
with 28 the pool base (v37, pushed later in the same pass) would take r31 as in retail."""
SCORE = ["Load__18UnkObject_801E67ECFi"]
NL = chr(10)
S = "    /* 0x4 */ bool (*exists)(const char *path, UnkFileSystem_800371D8 *fileSystem);" + NL
FE = ("    UnkFileSystem_800371D8 *fileSystem = fn_800371D8();" + NL + "    return fileSystem->exists(path, fileSystem);" + NL)
REPL = {
    "member": [(S, S + "    bool Exists(const char *path) { return exists(path, this); }" + NL), (FE, "    return fn_800371D8()->Exists(path);" + NL)],
    "member_direct": [(S, S + "    bool Exists(const char *path) { return exists(path, this); }" + NL), ("    if (!FileExists(path)) {", "    if (!fn_800371D8()->Exists(path)) {")],
    "fe_param": [("inline bool FileExists(const char *path) {" + NL + FE, "inline bool FileExists(const char *path, UnkFileSystem_800371D8 *fileSystem) {" + NL + "    return fileSystem->exists(path, fileSystem);" + NL), ("    if (!FileExists(path)) {", "    if (!FileExists(path, fn_800371D8())) {")],
}
FH = "inline bool FileExists(const char *path) {" + NL
REPL.update({
    "const_local": [(FE, "    UnkFileSystem_800371D8 *const fileSystem = fn_800371D8();" + NL + "    return fileSystem->exists(path, fileSystem);" + NL)],
    "split_decl": [(FE, "    UnkFileSystem_800371D8 *fileSystem;" + NL + "    fileSystem = fn_800371D8();" + NL + "    return fileSystem->exists(path, fileSystem);" + NL)],
    "deref": [(FE, "    UnkFileSystem_800371D8 *fileSystem = fn_800371D8();" + NL + "    return (*fileSystem->exists)(path, fileSystem);" + NL)],
    "fnptr": [(FE, "    UnkFileSystem_800371D8 *fileSystem = fn_800371D8();" + NL + "    bool (*exists)(const char *, UnkFileSystem_800371D8 *) = fileSystem->exists;" + NL + "    return exists(path, fileSystem);" + NL)],
    "static_inline": [(FH, "static inline bool FileExists(const char *path) {" + NL)],
    "defarg": [(FH + FE, "inline bool FileExists(const char *path, UnkFileSystem_800371D8 *fileSystem = fn_800371D8()) {" + NL + "    return fileSystem->exists(path, fileSystem);" + NL)],
    "local_in_load": [("    if (!FileExists(path)) {", "    UnkFileSystem_800371D8 *fileSystem = fn_800371D8();" + NL + "    if (!fileSystem->exists(path, fileSystem)) {")],
    "voidp": [(FE, "    void *fileSystem = fn_800371D8();" + NL + "    return ((UnkFileSystem_800371D8 *)fileSystem)->exists(path, (UnkFileSystem_800371D8 *)fileSystem);" + NL)],
})
HFS = "inline UnkFileSystem_800371D8 *FileSystem() {" + NL + "    return fn_800371D8();" + NL + "}" + NL
REPL.update({
    "fs_getter_inload": [(FH, HFS + FH), ("    if (!FileExists(path)) {", "    UnkFileSystem_800371D8 *fileSystem = FileSystem();" + NL + "    if (!fileSystem->exists(path, fileSystem)) {")],
    "fs_getter_top": [(FH, HFS + FH), ("    char path[0x80];" + NL, "    char path[0x80];" + NL + "    UnkFileSystem_800371D8 *fileSystem;" + NL), ("    if (!FileExists(path)) {", "    fileSystem = FileSystem();" + NL + "    if (!fileSystem->exists(path, fileSystem)) {")],
})
REPL.update({
    "assign_in_if": [("    char path[0x80];" + NL, "    char path[0x80];" + NL + "    UnkFileSystem_800371D8 *fileSystem;" + NL), ("    if (!FileExists(path)) {", "    if (!(fileSystem = fn_800371D8())->exists(path, fileSystem)) {")],
    "assign_in_if_last": [("    if (!FileExists(path)) {", "    UnkFileSystem_800371D8 *fileSystem;" + NL + "    if (!(fileSystem = fn_800371D8())->exists(path, fileSystem)) {")],
    "inl_assign": [(FE, "    UnkFileSystem_800371D8 *fileSystem;" + NL + "    return (fileSystem = fn_800371D8())->exists(path, fileSystem);" + NL)],
    "register_local": [("    if (!FileExists(path)) {", "    register UnkFileSystem_800371D8 *fileSystem = fn_800371D8();" + NL + "    if (!fileSystem->exists(path, fileSystem)) {")],
})
