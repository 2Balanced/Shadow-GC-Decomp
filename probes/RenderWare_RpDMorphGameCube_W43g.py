"""Wave 43, RenderWare/RpDMorphGameCube: fn_80444E7C UV and colour section declaration orders."""
SCORE = ["fn_80444E7C"]
UV = """    if (targetFlags & 0x4) {
        R1TexCoords *source = data->m_sources[index];
        s32 first = 1;
"""
UV2 = """    if (targetFlags & 0x4) {
        s32 first = 1;
        R1TexCoords *source = data->m_sources[index];
"""
UVRJ = """                R1TexCoords *delta;
                R1TexCoords *dst;
                u32 run;
                u32 j;
"""
UVRJ2 = """                R1TexCoords *delta;
                R1TexCoords *dst;
                u32 j;
                u32 run;
"""
CO = """    if (targetFlags & 0x8) {
        R1RGBA *source = data->m_sources[index];
        s32 first = 1;
"""
CO2 = """    if (targetFlags & 0x8) {
        s32 first = 1;
        R1RGBA *source = data->m_sources[index];
"""
CORJ = """                R1RGBA *delta;
                R1RGBA *dst;
                u32 run;
                u32 j;
"""
CORJ2 = """                R1RGBA *delta;
                R1RGBA *dst;
                u32 j;
                u32 run;
"""
REPL = {
 "uv_fs": [(UV, UV2)],
 "uv_rj": [(UVRJ, UVRJ2)],
 "uv_both": [(UV, UV2), (UVRJ, UVRJ2)],
 "co_fs": [(CO, CO2)],
 "co_rj": [(CORJ, CORJ2)],
 "co_both": [(CO, CO2), (CORJ, CORJ2)],
 "all": [(UV, UV2), (UVRJ, UVRJ2), (CO, CO2), (CORJ, CORJ2)],
}
REPL["fs_both"] = [(UV, UV2), (CO, CO2)]
