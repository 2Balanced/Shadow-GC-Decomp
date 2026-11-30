"""Wave 43 (w5): fn_8049988C, the stream's filter byte through an enum."""
SCORE = ["fn_8049988C"]
L1 = "    texture->filterAddressing = (header.filterAddressing & 0xFF) | (texture->filterAddressing & ~0xFF);\n"
SIG = "RwBool fn_8049988C(void *streamIn, void *textureOut, RwInt32 num) {"
ENUM = "typedef enum RwDlFilterMode { RWDLFILTERNA = 0, RWDLFILTERMASK = 0xFF } RwDlFilterMode;\n\n"
SET = """static inline void RwDlTextureSetFilterMode(RwDlTexture *texture, RwDlFilterMode filter) {
    texture->filterAddressing = (texture->filterAddressing & ~0xFF) | ((RwUInt32)filter & 0xFF);
}

"""
SET2 = """static inline void RwDlTextureSetFilterMode(RwDlTexture *texture, RwDlFilterMode filter) {
    texture->filterAddressing = ((RwUInt32)filter & 0xFF) | (texture->filterAddressing & ~0xFF);
}

"""
REPL = {
    "en1": [(SIG, ENUM + SET + SIG), (L1, "    RwDlTextureSetFilterMode(texture, (RwDlFilterMode)(header.filterAddressing & 0xFF));\n")],
    "en2": [(SIG, ENUM + SET2 + SIG), (L1, "    RwDlTextureSetFilterMode(texture, (RwDlFilterMode)(header.filterAddressing & 0xFF));\n")],
    "en3": [(SIG, ENUM + SET + SIG), (L1, "    RwDlTextureSetFilterMode(texture, (RwDlFilterMode)header.filterAddressing);\n")],
    "en4": [(SIG, ENUM + SIG), (L1, "    texture->filterAddressing = ((RwUInt32)(RwDlFilterMode)(header.filterAddressing & 0xFF) & 0xFF) | (texture->filterAddressing & ~0xFF);\n")],
    "en5": [(SIG, ENUM + SIG), (L1, "    texture->filterAddressing = (texture->filterAddressing & ~0xFF) | ((RwUInt32)(RwDlFilterMode)(header.filterAddressing & 0xFF) & 0xFF);\n")],
    "mac": [(SIG, "#define RwDlTextureSetFilterMode(t, f) ((t)->filterAddressing = (((t)->filterAddressing & 0xFFFFFF00) | (((RwUInt32)(f)) & 0xFF)))\n" + SIG),
            (L1, "    RwDlTextureSetFilterMode(texture, header.filterAddressing & 0xFF);\n")],
}
