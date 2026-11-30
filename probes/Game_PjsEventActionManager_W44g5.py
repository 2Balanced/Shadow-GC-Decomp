"""Wave 44 (g5): FindScenes (format r31, counter r30, this r29 in retail: nothing set aside).
Under GC/2.7 this has 19 neighbours and is coloured first; variants take one value out."""
SCORE = ["FindScenes__22TPjsEventActionManagerFv"]
NL = chr(10)
C = "        if (FileExists(fileName)) {" + NL
REPL = {
    "written": [(C, "        UnkFileSystem_800371D8 *fileSystem = fn_800371D8();" + NL + "        if (fileSystem->exists(fileName, fileSystem)) {" + NL)],
    "written_top": [("    char fileName[0x40];" + NL, "    char fileName[0x40];" + NL + "    UnkFileSystem_800371D8 *fileSystem;" + NL), (C, "        fileSystem = fn_800371D8();" + NL + "        if (fileSystem->exists(fileName, fileSystem)) {" + NL)],
    "neq": [(C, "        if (FileExists(fileName) != false) {" + NL)],
    "chain1": [("    m_sceneIndex = 0;" + NL + "    m_state = 0;" + NL, "    m_sceneIndex = m_state = 0;" + NL)],
    "chain2": [("    m_sceneCount = 0;" + NL + "    m_nextScene = 0;" + NL, "    m_sceneCount = m_nextScene = 0;" + NL)],
    "chain2b": [("    m_sceneCount = 0;" + NL + "    m_nextScene = 0;" + NL, "    m_nextScene = m_sceneCount = 0;" + NL)],
    "state8_else": [("    if (m_sceneCount <= 0) {" + NL + "        m_state = 8;" + NL + "    }", "    if (m_sceneCount > 0) {" + NL + "        return;" + NL + "    }" + NL + "    m_state = 8;")],
    "inc": [("            m_scenes[m_sceneCount] = i;" + NL + "            m_sceneCount++;", "            m_scenes[m_sceneCount++] = i;")],
}

FE = "    UnkFileSystem_800371D8 *fileSystem = fn_800371D8();" + NL + "    return fileSystem->exists(path, fileSystem);" + NL
SP = "        sprintf(fileName, \"event\\event%04d_scene%c.one\", lbl_805EF2A0, (char)('A' + i));" + NL
REPL.update({
    "fe_const": [(FE, "    UnkFileSystem_800371D8 *const fileSystem = fn_800371D8();" + NL + "    return fileSystem->exists(path, fileSystem);" + NL)],
    "fe_cast": [(FE, "    UnkFileSystem_800371D8 *fileSystem = (UnkFileSystem_800371D8 *)fn_800371D8();" + NL + "    return fileSystem->exists(path, fileSystem);" + NL)],
    "fe_ref": [(FE, "    UnkFileSystem_800371D8 &fileSystem = *fn_800371D8();" + NL + "    return fileSystem.exists(path, &fileSystem);" + NL)],
    "fe_local_res": [(FE, FE.replace("    return fileSystem->exists(path, fileSystem);", "    bool found = fileSystem->exists(path, fileSystem);" + NL + "    return found;"))],
    "sp_first": [(SP + C, "        bool found;" + NL + SP + "        found = FileExists(fileName);" + NL + "        if (found) {" + NL)],
    "loop_inl": [("    for (int i = 0; i < 12; i++) {", "    int i;" + NL + "    for (i = 0; i < 12; i++) {")],
    "i_top": [("    char fileName[0x40];" + NL, "    int i;" + NL + "    char fileName[0x40];" + NL), ("    for (int i = 0; i < 12; i++) {", "    for (i = 0; i < 12; i++) {")],
})
