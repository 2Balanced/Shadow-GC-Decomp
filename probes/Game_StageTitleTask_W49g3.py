"""Wave 49 (g3): Load. Ways to make FileExists's local the call's own temporary (one coalesced
copy fewer for this): reference returns, shared addresses, conversions."""
SCORE = ["Load__18UnkObject_801E67ECFi"]
NL = chr(10)
DECL = "UnkFileSystem_800371D8 *fn_800371D8(void);" + NL
FE = ("    UnkFileSystem_800371D8 *fileSystem = fn_800371D8();" + NL + "    return fileSystem->exists(path, fileSystem);" + NL)
def fe(body):
    return [(FE, body)]
REPL = {
    "base": [],
    "ref_ret": [(DECL, "UnkFileSystem_800371D8 &fn_800371D8(void);" + NL),
                (FE, "    UnkFileSystem_800371D8 &fileSystem = fn_800371D8();" + NL + "    return fileSystem.exists(path, &fileSystem);" + NL)],
    "ref_ret_ptr": [(DECL, "UnkFileSystem_800371D8 &fn_800371D8(void);" + NL),
                (FE, "    UnkFileSystem_800371D8 *fileSystem = &fn_800371D8();" + NL + "    return fileSystem->exists(path, fileSystem);" + NL)],
    "addr_deref": fe("    UnkFileSystem_800371D8 *fileSystem = &*fn_800371D8();" + NL + "    return fileSystem->exists(path, fileSystem);" + NL),
    "addr_idx": fe("    UnkFileSystem_800371D8 *fileSystem = &fn_800371D8()[0];" + NL + "    return fileSystem->exists(path, fileSystem);" + NL),
    "plus0": fe("    UnkFileSystem_800371D8 *fileSystem = fn_800371D8() + 0;" + NL + "    return fileSystem->exists(path, fileSystem);" + NL),
    "u32ret": [(DECL, "u32 fn_800371D8(void);" + NL),
               (FE, "    UnkFileSystem_800371D8 *fileSystem = (UnkFileSystem_800371D8 *)fn_800371D8();" + NL + "    return fileSystem->exists(path, fileSystem);" + NL)],
    "u32local": [(DECL, "u32 fn_800371D8(void);" + NL),
               (FE, "    u32 fileSystem = fn_800371D8();" + NL + "    return ((UnkFileSystem_800371D8 *)fileSystem)->exists(path, (UnkFileSystem_800371D8 *)fileSystem);" + NL)],
    "ref_local": fe("    UnkFileSystem_800371D8 &fileSystem = *fn_800371D8();" + NL + "    return fileSystem.exists(path, &fileSystem);" + NL),
    "addr_member": fe("    UnkFileSystem_800371D8 *fileSystem = fn_800371D8();" + NL + "    return (&fileSystem->exists)[0](path, fileSystem);" + NL),
    "noinline_local_ret": fe("    return fn_800371D8()->exists(path, fn_800371D8());" + NL),
}
IF = "    if (!FileExists(path)) {"
DP = "    char path[0x80];" + NL
REPL.update({
    "comma_top": [(DP, DP + "    UnkFileSystem_800371D8 *fileSystem;" + NL), (IF, "    if (!(fileSystem = fn_800371D8(), fileSystem->exists(path, fileSystem))) {")],
    "comma_first": [("    char path[0x80];" + NL, "    UnkFileSystem_800371D8 *fileSystem;" + NL + "    char path[0x80];" + NL), (IF, "    if (!(fileSystem = fn_800371D8(), fileSystem->exists(path, fileSystem))) {")],
    "stmt_top": [(DP, DP + "    UnkFileSystem_800371D8 *fileSystem;" + NL), (IF, "    fileSystem = fn_800371D8();" + NL + "    if (!fileSystem->exists(path, fileSystem)) {")],
})
