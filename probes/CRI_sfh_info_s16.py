"""16-bit swap (sfh_info.c, wave 46 c7)."""
OLD = """static inline s16 SfhSwap16(s32 v) {
    return (s16)(u16)(((v >> 8) & 0xFF) | ((v << 8) & 0xFF00));
}"""
V=[]
for ty in ["s32","u32","s16","u16"]:
    for rt in ["s16"]:
        for e in ["(s16)(u16)(((v >> 8) & 0xFF) | ((v << 8) & 0xFF00))",
                  "(s16)(((v >> 8) & 0xFF) | ((v << 8) & 0xFF00))",
                  "(s16)(u16)(((v << 8) & 0xFF00) | ((v >> 8) & 0xFF))",
                  "(u16)(((v >> 8) & 0xFF) | ((v << 8) & 0xFF00))",
                  "(((v >> 8) & 0xFF) | ((v << 8) & 0xFF00))",
                  "(((v >> 8) & 0xFF) | (v << 8))"]:
            V.append("static inline %s SfhSwap16(%s v) {\n    return %s;\n}" % (rt, ty, e))
ALTS = {"h": (OLD, V)}
