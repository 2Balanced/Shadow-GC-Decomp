"""Wave 43: Draw - int against s32 (long) for the raster sizes and the locals (the type lever of
Game/TGiCommandWindow.cpp's UpdateWindow)."""
import itertools
SCORE = ["Draw__22UnkScreenBlur_8042DA00Fv"]
_src = open("src/Game/EffectScreenBlurRW3.cpp", encoding="utf-8").read()
F = "void UnkScreenBlur_8042DA00::Draw() {\n"
_s = _src.index(F)
_e = _src.index("\n}\n", _s) + 3
FN = _src[_s:_e]
RAS = "struct RwRaster_8042DA00 {\n    /* 0x00 */ RwRaster_8042DA00 *parent;\n    /* 0x04 */ u8 field_0x4[0xC - 0x4];\n    /* 0x0C */ s32 width;\n    /* 0x10 */ s32 height;\n};\n"
assert RAS in _src
LW = "    s32 width = frameBuffer->width;\n    s32 height = frameBuffer->height;\n"
assert LW in FN
REPL = {}
for rt, lt, xt in itertools.product(("s32", "int"), ("s32", "int"), ("s16", "short")):
    fn = FN.replace(LW, "    %s width = frameBuffer->width;\n    %s height = frameBuffer->height;\n" % (lt, lt)).replace("    s16 x;\n    s16 y;\n", "    %s x;\n    %s y;\n" % (xt, xt))
    REPL["r%s_l%s_x%s" % (rt, lt, xt)] = [(RAS, RAS.replace("s32 width", rt + " width").replace("s32 height", rt + " height")), (FN, fn)]
