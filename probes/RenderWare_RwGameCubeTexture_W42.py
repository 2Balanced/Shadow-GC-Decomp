# Wave 42 probes for RenderWare/RwGameCubeTexture: fn_8049A518, the unpalettised GXInitTexObj call
# (retail loads the width and height into r12/r11 ahead of the wrap-mode lookups).
CALL = """        GXInitTexObj(texObj, ext->pixels, raster->width, raster->height, ext->texFormat,
                     sDlAddressModes[(texture->filterAddressing >> 8) & 0xF],
                     sDlAddressModes[(texture->filterAddressing >> 12) & 0xF], (format >> 15) & 1);
"""
SIG = "void fn_8049A518("
H1 = """static inline void RwDlTexObjInit(GXTexObj *texObj, RwDlRasterExt *ext, RwDlRaster *raster, GXTexWrapMode wrapS,
                                  GXTexWrapMode wrapT, GXBool mipmap) {
    GXInitTexObj(texObj, ext->pixels, raster->width, raster->height, ext->texFormat, wrapS, wrapT, mipmap);
}

"""
H2 = """static inline void RwDlTexObjInit(GXTexObj *texObj, void *pixels, u16 width, u16 height, GXTexFmt format,
                                  GXTexWrapMode wrapS, GXTexWrapMode wrapT, GXBool mipmap) {
    GXInitTexObj(texObj, pixels, width, height, format, wrapS, wrapT, mipmap);
}

"""
H3 = """static inline void RwDlTexObjInit(GXTexObj *texObj, RwDlRasterExt *ext, RwDlRaster *raster, RwUInt32 filterAddressing,
                                  RwInt32 format) {
    GXInitTexObj(texObj, ext->pixels, raster->width, raster->height, ext->texFormat,
                 sDlAddressModes[(filterAddressing >> 8) & 0xF], sDlAddressModes[(filterAddressing >> 12) & 0xF],
                 (format >> 15) & 1);
}

"""
REPL = {
    "h1": [(SIG, H1 + SIG), (CALL, "        RwDlTexObjInit(texObj, ext, raster, sDlAddressModes[(texture->filterAddressing >> 8) & 0xF],\n                       sDlAddressModes[(texture->filterAddressing >> 12) & 0xF], (format >> 15) & 1);\n")],
    "h2": [(SIG, H2 + SIG), (CALL, "        RwDlTexObjInit(texObj, ext->pixels, raster->width, raster->height, ext->texFormat,\n                       sDlAddressModes[(texture->filterAddressing >> 8) & 0xF],\n                       sDlAddressModes[(texture->filterAddressing >> 12) & 0xF], (format >> 15) & 1);\n")],
    "h3": [(SIG, H3 + SIG), (CALL, "        RwDlTexObjInit(texObj, ext, raster, texture->filterAddressing, format);\n")],
    "wh": [(CALL, "        {\n            u16 width = raster->width;\n            u16 height = raster->height;\n\n            GXInitTexObj(texObj, ext->pixels, width, height, ext->texFormat,\n                         sDlAddressModes[(texture->filterAddressing >> 8) & 0xF],\n                         sDlAddressModes[(texture->filterAddressing >> 12) & 0xF], (format >> 15) & 1);\n        }\n")],
}
SCORE = ["fn_8049A518"]
G = """static inline RwInt32 RwDlRasterGetWidth(RwDlRaster *raster) {
    return raster->width;
}

static inline RwInt32 RwDlRasterGetHeight(RwDlRaster *raster) {
    return raster->height;
}

"""
REPL.update({
    "g_wh": [(SIG, G + SIG), (CALL, CALL.replace("raster->width, raster->height", "RwDlRasterGetWidth(raster), RwDlRasterGetHeight(raster)"))],
    "g_hw_both": [(SIG, G + SIG), (CALL, CALL.replace("raster->width, raster->height", "RwDlRasterGetWidth(raster), RwDlRasterGetHeight(raster)")),
                  ("        GXInitTexObjCI(texObj, ext->pixels, raster->width, raster->height,", "        GXInitTexObjCI(texObj, ext->pixels, RwDlRasterGetWidth(raster), RwDlRasterGetHeight(raster),")],
})
