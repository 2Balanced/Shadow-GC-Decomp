"""Wave 53 (R1): fn_80444E7C: colsim wants the texture-coordinate block's run counter (v35)
numbered above the declared locals (68.5+): the counter as a later web of a shared variable."""
SCORE = ["fn_80444E7C"]
_src = open("src/RenderWare/RpDMorphGameCube.c", "rb").read().decode().replace("\r\n", "\n")
a = _src.index("    if (targetFlags & 0x4) {\n")
b = _src.index("    DCStoreRange(&RES_OF(instance->streams[0].data)->instance,")
TB = _src[a:b]
RUN = "                u32 run;\n"
TOPD = "    u32 i;\n\n    geometry = atomic->m_geometry;\n"
REPL = {
 # texcoord block's run -> the function's i reused? no: a function-scope run used only there
 "fs_run": [(TB, TB.replace(RUN, "")), (TOPD, "    u32 i;\n    u32 run;\n\n    geometry = atomic->m_geometry;\n")],
 "fs_run0": [(TB, TB.replace(RUN, "")), ("    u32 geometryFlags;\n", "    u32 run;\n    u32 geometryFlags;\n")],
 "all_run": [(RUN, ""), (TB, TB.replace(RUN, "")), (TOPD, "    u32 i;\n    u32 run;\n\n    geometry = atomic->m_geometry;\n")],
 "idx": [(TB, TB.replace(RUN, "").replace("for (run = 0; run < target->m_runsSize; run++)", "for (index2 = 0; index2 < target->m_runsSize; index2++)").replace("m_runs[run]", "m_runs[index2]")), (TOPD, "    u32 i;\n    u32 index2;\n\n    geometry = atomic->m_geometry;\n")],
}
