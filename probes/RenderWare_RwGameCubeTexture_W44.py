"""Wave 44 (w5): fn_8049A518: the types of GXInitTexObj's arguments at the call (the callee's
declared types steer the order the arguments are loaded in)."""
CALL = """        GXInitTexObj(texObj, ext->pixels, raster->width, raster->height, ext->texFormat,
                     sDlAddressModes[(texture->filterAddressing >> 8) & 0xF],
                     sDlAddressModes[(texture->filterAddressing >> 12) & 0xF], (format >> 15) & 1);
        minFilter = sDlFilterModes[texture->filterAddressing & 0xFF][0];"""
def call(w, f, a, m):
    W = {"0": ("raster->width", "raster->height"), "1": ("(u16)raster->width", "(u16)raster->height"), "2": ("(RwUInt16)raster->width", "(RwUInt16)raster->height")}[w]
    F = {"0": "ext->texFormat", "1": "(GXTexFmt)ext->texFormat"}[f]
    A = {"0": "%s", "1": "(GXTexWrapMode)%s"}[a]
    M = {"0": "(format >> 15) & 1", "1": "(GXBool)((format >> 15) & 1)", "2": "(format & 0x8000) != 0", "3": "(format & 0x8000) ? GX_TRUE : GX_FALSE"}[m]
    return """        GXInitTexObj(texObj, ext->pixels, %s, %s, %s,
                     %s,
                     %s, %s);
        minFilter = sDlFilterModes[texture->filterAddressing & 0xFF][0];""" % (W[0], W[1], F, A % "sDlAddressModes[(texture->filterAddressing >> 8) & 0xF]", A % "sDlAddressModes[(texture->filterAddressing >> 12) & 0xF]", M)
import itertools
ALTS = {
    "call": (CALL, [call(w, f, a, m) for w, f, a, m in itertools.product("012", "01", "01", "0123") if (w, f, a, m) != ("0", "0", "0", "0")]),
    "proto": ("void GXInitTexObj(GXTexObj *obj, void *image_ptr, u16 width, u16 height, GXTexFmt format,",
              ["void GXInitTexObj(GXTexObj *obj, void *image_ptr, u16 width, u16 height, s32 format,",
               "void GXInitTexObj(GXTexObj *obj, void *image_ptr, const u16 width, const u16 height, GXTexFmt format,",
               "void GXInitTexObj(GXTexObj *obj, void *image_ptr, s32 width, s32 height, GXTexFmt format,",
               "void GXInitTexObj(GXTexObj *obj, void *image_ptr, u32 width, u32 height, GXTexFmt format,"], "dolphin/gx.h"),
}
ALTS_MODE = "cross"
