"""Wave 44 (w5): fn_804A1A08: the addressing read as an inline function (retail has the result in
r3 and copies it to r6 in both arms) and the two addressing fields joined before the texture's
other bits (retail: rlwinm, rlwimi, then `or` with the masked word)."""
SCORE = ["fn_804A1A08"]
SIG = "RwTexture *fn_804A1A08(RwTexture *baseTexture, RwTexture *heightTexture) {"
OLDSEL = """    if (baseTexture != NULL) {
        u32 u = (baseTexture->filterAddressing >> 8) & 0xF;
        u32 v = (baseTexture->filterAddressing >> 12) & 0xF;
        addressing = (u == v) ? v : 0;
        filter = baseTexture->filterAddressing & 0xFF;
    } else {
        u32 u = (heightTexture->filterAddressing >> 8) & 0xF;
        u32 v = (heightTexture->filterAddressing >> 12) & 0xF;
        addressing = (u == v) ? v : 0;
        filter = heightTexture->filterAddressing & 0xFF;
    }
"""
OLDSET = """    texture->filterAddressing = (texture->filterAddressing & 0xFFFF00FF) | ((addressing << 8) & 0xF00) |
                                ((addressing << 12) & 0xF000);
"""
SEL = """    if (baseTexture != NULL) {
        addressing = MatFXTexAddressing(baseTexture);
        filter = baseTexture->filterAddressing & 0xFF;
    } else {
        addressing = MatFXTexAddressing(heightTexture);
        filter = heightTexture->filterAddressing & 0xFF;
    }
"""
INL = {
 "ifret": """static inline s32 MatFXTexAddressing(const RwTexture *texture) {
    u32 u = (texture->filterAddressing >> 8) & 0xF;
    u32 v = (texture->filterAddressing >> 12) & 0xF;
    if (u == v) return v;
    return 0;
}

""",
 "ifret2": """static inline s32 MatFXTexAddressing(const RwTexture *texture) {
    u32 u = (texture->filterAddressing >> 8) & 0xF;
    u32 v = (texture->filterAddressing >> 12) & 0xF;
    if (u != v) return 0;
    return v;
}

""",
 "tern": """static inline s32 MatFXTexAddressing(const RwTexture *texture) {
    u32 u = (texture->filterAddressing >> 8) & 0xF;
    u32 v = (texture->filterAddressing >> 12) & 0xF;
    return (u == v) ? v : 0;
}

""",
 "ternx": """static inline s32 MatFXTexAddressing(const RwTexture *texture) {
    return (((texture->filterAddressing >> 8) & 0xF) == ((texture->filterAddressing >> 12) & 0xF)) ? ((texture->filterAddressing >> 12) & 0xF) : 0;
}

""",
 "ifretx": """static inline s32 MatFXTexAddressing(const RwTexture *texture) {
    if (((texture->filterAddressing >> 8) & 0xF) == ((texture->filterAddressing >> 12) & 0xF)) {
        return (texture->filterAddressing >> 12) & 0xF;
    }
    return 0;
}

""",
}
SET = {
 "s0": OLDSET,
 "s1": "    texture->filterAddressing = (texture->filterAddressing & 0xFFFF00FF) | (((addressing << 8) & 0xF00) | ((addressing << 12) & 0xF000));\n",
 "s2": "    texture->filterAddressing = (texture->filterAddressing & 0xFFFF00FF) | (((addressing << 12) & 0xF000) | ((addressing << 8) & 0xF00));\n",
 "s3": "    texture->filterAddressing = (((addressing << 8) & 0xF00) | ((addressing << 12) & 0xF000)) | (texture->filterAddressing & 0xFFFF00FF);\n",
}
REPL = {}
for ik, iv in INL.items():
    for sk, sv in SET.items():
        REPL[ik + "_" + sk] = [(OLDSEL, SEL), (SIG, iv + SIG)] + ([(OLDSET, sv)] if sk != "s0" else [])
for sk, sv in SET.items():
    if sk != "s0":
        REPL["cur_" + sk] = [(OLDSET, sv)]
