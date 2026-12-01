import itertools
OLD = """static inline u32 SfhSwap32(u32 v) {
    return (v >> 24) | ((v >> 8) & 0xFF00) | ((v << 8) & 0xFF0000) | (v << 24);
}"""
SCORE = ["fn_8040102C"]
REPL = {}
T1 = ["(v >> 24)", "((v >> 8) & 0xFF00)", "((v << 8) & 0xFF0000)", "(v << 24)"]
T2 = ["((v >> 24) & 0xFF)", "((v & 0xFF0000) >> 8)", "((v & 0xFF00) << 8)", "((v & 0xFF) << 24)"]
for tn, T in (("a", T1), ("b", T2)):
    for p in itertools.permutations(range(4)):
        e = " | ".join(T[i] for i in p)
        for ty in ("u32", "s32"):
            REPL["%s%s%s" % (tn, "".join(map(str, p)), ty[0])] = [(OLD, "static inline %s SfhSwap32(%s v) {\n    return %s;\n}" % (ty, ty, e))]
REPL["plus"] = [(OLD, "static inline u32 SfhSwap32(u32 v) {\n    return (v << 24) + ((v << 8) & 0xFF0000) + ((v >> 8) & 0xFF00) + (v >> 24);\n}")]
REPL["bytes"] = [(OLD, "static inline u32 SfhSwap32(u32 v) {\n    u8 *p = (u8 *)&v;\n    return (p[3] << 24) | (p[2] << 16) | (p[1] << 8) | p[0];\n}")]
REPL["xu8"] = [(OLD, "static inline u32 SfhSwap32(u32 v) {\n    return ((u32)(u8)v << 24) | ((u32)(u8)(v >> 8) << 16) | ((u32)(u8)(v >> 16) << 8) | (u8)(v >> 24);\n}")]
REPL["m1"] = [(OLD, "static inline s32 SfhSwap32(s32 v) {\n    return (v << 24) | ((v << 8) & 0xFF0000) | ((v >> 8) & 0xFF00) | ((v >> 24) & 0xFF);\n}")]
REPL["m2"] = [(OLD, "static inline s32 SfhSwap32(s32 v) {\n    return (v << 24) | ((v << 8) & 0xFF0000) | ((v >> 8) & 0xFF00) | ((u32)v >> 24);\n}")]
REPL["m3"] = [(OLD, "static inline u32 SfhSwap32(s32 v) {\n    return (v << 24) | ((v << 8) & 0xFF0000) | ((v >> 8) & 0xFF00) | ((v >> 24) & 0xFF);\n}")]
REPL["m4"] = [(OLD, "static inline s32 SfhSwap32(u32 v) {\n    return (v << 24) | ((v << 8) & 0xFF0000) | ((v >> 8) & 0xFF00) | (v >> 24);\n}")]
REPL["m5"] = [(OLD, "static inline s32 SfhSwap32(s32 v) {\n    return ((v & 0xFF) << 24) | ((v & 0xFF00) << 8) | ((v >> 8) & 0xFF00) | ((v >> 24) & 0xFF);\n}")]
def F(ty, body):
    return [(OLD, "static inline %s SfhSwap32(%s v) {\n%s\n}" % (ty, ty, body))]
REPL["s1"] = F("u32", "    u32 r;\n\n    r = (v << 24) | ((v << 8) & 0xFF0000) | ((v >> 8) & 0xFF00);\n    r |= v >> 24;\n    return r;")
REPL["s2"] = F("u32", "    u32 r;\n\n    r = v << 24;\n    r |= (v << 8) & 0xFF0000;\n    r |= (v >> 8) & 0xFF00;\n    r |= v >> 24;\n    return r;")
REPL["s3"] = F("u32", "    u32 r;\n\n    r = (v << 8) & 0xFF0000;\n    r |= v << 24;\n    r |= (v >> 8) & 0xFF00;\n    r |= v >> 24;\n    return r;")
REPL["s4"] = F("s32", "    return (v << 24) | ((v << 8) & 0xFF0000) | ((v >> 8) & 0xFF00) | (u8)(v >> 24);")
REPL["s5"] = F("s32", "    return (v << 24) | ((v << 8) & 0xFF0000) | ((v >> 8) & 0xFF00) | ((v >> 24) & 0xFF);")
REPL["s6"] = F("u32", "    return ((v << 8) & 0xFF0000) | (v << 24) | ((v >> 8) & 0xFF00) | (v >> 24);")
REPL["s7"] = F("s32", "    return ((v << 8) & 0xFF0000) | (v << 24) | ((v >> 8) & 0xFF00) | ((v >> 24) & 0xFF);")
REPL["s8"] = F("s32", "    return (s32)((((u32)v << 24) | ((u32)v >> 24)) | (((u32)v >> 8) & 0xFF00) | (((u32)v << 8) & 0xFF0000));")
REPL["s9"] = F("u32", "    return ((v << 24) | (v >> 24)) | (((v >> 8) & 0xFF00) | ((v << 8) & 0xFF0000));")
REPL["s10"] = F("u32", "    return (((v << 24) | ((v << 8) & 0xFF0000)) | ((v >> 8) & 0xFF00)) | (v >> 24);")
