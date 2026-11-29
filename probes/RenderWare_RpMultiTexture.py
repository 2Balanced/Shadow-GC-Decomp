# Wave 42 tables, built from the unit's source as it stood when each round ran; once a winning
# shape was adopted the anchors of the earlier rounds may be gone, and those variants then
# compile the current source unchanged.
# MTDataCreate as expanded in fn_804A87D8 / fn_804A8B08: retail colours the definition and the count
# ahead of the size.
SYMBOLS = {"fn_804A87D8": "RpMaterial *fn_804A87D8(", }
_src = open(__file__.replace("probes", "src").replace("RenderWare_RpMultiTexture.py", "RenderWare/RpMultiTexture.c"), encoding="utf-8").read().replace("\r\n", "\n")
_old = _src[_src.index("static inline MTData *MTDataCreate(MTPlatformInfo *def, u32 numTextures) {"):]
_old = _old[:_old.index("\n}\n") + 3]
_new1 = """static inline MTData *MTDataCreate(MTPlatformInfo *def, u32 numTextures) {
    MTData *data = (MTData *)RwEngineInstance->memAlloc(def->extraSize + sizeof(MTData), 0x103012C);
    if (data == NULL) {
        RWERROR(0x120, (0x80000013, def->extraSize + sizeof(MTData)));
        return NULL;
    }
    memset(data, 0, def->extraSize + sizeof(MTData));
    data->def = def;
    data->numTextures = numTextures;
    if (def->extraSize != 0) {
        data->extra = data + 1;
    }
    return data;
}
"""
_new2 = _old.replace("    u32 size = def->extraSize + sizeof(MTData);\n    MTData *data = (MTData *)RwEngineInstance->memAlloc(size, 0x103012C);\n",
                     "    MTData *data;\n    u32 size = def->extraSize + sizeof(MTData);\n    data = (MTData *)RwEngineInstance->memAlloc(size, 0x103012C);\n")
_new3 = _old.replace("    u32 size = def->extraSize + sizeof(MTData);\n    MTData *data = (MTData *)RwEngineInstance->memAlloc(size, 0x103012C);\n",
                     "    MTData *data;\n    u32 size;\n    size = def->extraSize + sizeof(MTData);\n    data = (MTData *)RwEngineInstance->memAlloc(size, 0x103012C);\n")
_new4 = _old.replace("static inline MTData *MTDataCreate(MTPlatformInfo *def, u32 numTextures) {", "static inline MTData *MTDataCreate(MTPlatformInfo *const def, const u32 numTextures) {")
REPL = {"noSize": [(_old, _new1)], "dataFirst": [(_old, _new2)], "dataFirst2": [(_old, _new3)], "constParams": [(_old, _new4)]}
SCORE = ["fn_804A87D8", "fn_804A8B08"]
