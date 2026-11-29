# Wave 42 probes for RenderWare/RwGameCubeRaster: fn_80495C54 (RasterLock): retail adds the
# image base as pixels + offset.
import os as _os
_src = open(_os.path.join(_os.path.dirname(__file__), "..", "src", "RenderWare", "RwGameCubeRaster.c"), encoding="utf-8").read()
LOOP = """        offset = 0;
        i = level;
        while (i--) {
            offset += fn_80495428(raster, i);
        }
        offset += (RwUInt32)ext->pixels;
"""
assert LOOP in _src
H0 = "RwBool fn_80495C54(void *pixelsOut, void *inOut, RwInt32 flags) {\n"
INL = """static RwUInt32 LevelOffset(RwDlRaster *raster, RwUInt8 level) {
    RwUInt32 offset = 0;

    while (level--) {
        offset += fn_80495428(raster, level);
    }
    return offset;
}

"""
INL2 = """static RwUInt32 LevelOffset(RwDlRaster *raster, RwUInt8 level) {
    RwUInt32 offset = 0;
    RwUInt8 i = level;

    while (i--) {
        offset += fn_80495428(raster, i);
    }
    return offset;
}

"""
REPL = {
    "swap": [(LOOP, LOOP.replace("        offset += (RwUInt32)ext->pixels;\n", "        offset = (RwUInt32)ext->pixels + offset;\n"))],
    "inl": [(H0, "#pragma push\n#pragma auto_inline on\n" + INL + "#pragma pop\n" + H0),
            (LOOP, "        offset = (RwUInt32)ext->pixels + LevelOffset(raster, level);\n")],
    "inl2": [(H0, "#pragma push\n#pragma auto_inline on\n" + INL2 + "#pragma pop\n" + H0),
             (LOOP, "        offset = (RwUInt32)ext->pixels + LevelOffset(raster, level);\n")],
    "inl3": [(H0, "static inline " + INL[len("static "):] + H0),
             (LOOP, "        offset = (RwUInt32)ext->pixels + LevelOffset(raster, level);\n")],
    "inl4": [(H0, "static inline " + INL2[len("static "):] + H0),
             (LOOP, "        offset = (RwUInt32)ext->pixels + LevelOffset(raster, level);\n")],
    "inl5": [(H0, "static inline " + INL2[len("static "):] + H0),
             (LOOP, "        offset = LevelOffset(raster, level);\n        offset += (RwUInt32)ext->pixels;\n")],
}
SCORE = ["fn_80495C54"]
