"""Wave 47 (g2): FindScenes, this at 29 neighbours; variants that drop one coalesced copy."""
SCORE = ["FindScenes__22TPjsEventActionManagerFv"]
NL = chr(10)
C = "        if (FileExists(fileName)) {" + NL
ST = "    /* 0x4 */ bool (*exists)(const char *path, UnkFileSystem_800371D8 *fileSystem);" + NL
FE = "    UnkFileSystem_800371D8 *fileSystem = fn_800371D8();" + NL + "    return fileSystem->exists(path, fileSystem);" + NL
MEM = ST + "    bool Exists(const char *path) { return exists(path, this); }" + NL
REPL = {
    "member_direct": [(ST, MEM), (C, "        if (fn_800371D8()->Exists(fileName)) {" + NL)],
    "register_fs": [(FE, "    register UnkFileSystem_800371D8 *fileSystem = fn_800371D8();" + NL + "    return fileSystem->exists(path, fileSystem);" + NL)],
    "fs_param": [(FE, "    return path != 0;" + NL), ("inline bool FileExists(const char *path) {", "inline bool FileExists2(UnkFileSystem_800371D8 *fileSystem, const char *path) {" + NL + "    return fileSystem->exists(path, fileSystem);" + NL + "}" + NL + "inline bool FileExists(const char *path) {"), (C, "        if (FileExists2(fn_800371D8(), fileName)) {" + NL)],
    "letter_i_first": [("(char)('A' + i)", "(char)(i + 'A')")],
    "void_fs": [(ST, "    /* 0x4 */ bool (*exists)(const char *path, void *fileSystem);" + NL)],
    "static_inl": [("inline bool FileExists(const char *path) {", "static inline bool FileExists(const char *path) {")],
    "fs_assign": [(FE, "    UnkFileSystem_800371D8 *fileSystem;" + NL + "    fileSystem = fn_800371D8();" + NL + "    return fileSystem->exists(path, fileSystem);" + NL)],
    "fs_ternary": [(FE, "    UnkFileSystem_800371D8 *fileSystem = fn_800371D8();" + NL + "    return fileSystem->exists(path, fileSystem) ? true : false;" + NL)],
}
