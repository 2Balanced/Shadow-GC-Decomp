# Wave 42 tables, built from the unit's source as it stood when each round ran; once a winning
# shape was adopted the anchors of the earlier rounds may be gone, and those variants then
# compile the current source unchanged.
# fn_804A09D0 (the material copy callback): retail keeps the effect's offset in r0 and the switch
# value in r3.
import re as _re
SYMBOLS = {"fn_804A09D0": "void *fn_804A09D0(void *dstObject, const void *srcObject, s32 offset, s32 size) {"}
_src = open(__file__.replace("probes", "src").replace("RenderWare_RpMatFX.py", "RenderWare/RpMatFX.c"), encoding="utf-8").read().replace("\r\n", "\n")
_a = _src.index(SYMBOLS["fn_804A09D0"]) + len(SYMBOLS["fn_804A09D0"])
_i = _src.index("{", _a - 1)
_d = 0
for _k in range(_i, len(_src)):
    if _src[_k] == "{": _d += 1
    elif _src[_k] == "}":
        _d -= 1
        if _d == 0: break
_B = _src[_i + 1:_k]

_dst = "            MatFXEffectData *dstEffect = &dstData->data[i];\n"
if not (_dst in _B):
    pass
BODIES = {"fn_804A09D0": {
    "dstTop": _B.replace(_dst, "").replace("        const MatFXEffectData *srcEffect = &srcData->data[i];\n",
        "        const MatFXEffectData *srcEffect = &srcData->data[i];\n        MatFXEffectData *dstEffect = &dstData->data[i];\n"),
    "dstTop2": _B.replace(_dst, "").replace("        const MatFXEffectData *srcEffect = &srcData->data[i];\n",
        "        MatFXEffectData *dstEffect = &dstData->data[i];\n        const MatFXEffectData *srcEffect = &srcData->data[i];\n"),
    "flagVar": _B.replace("        switch (srcEffect->flag) {", "        s32 flag = srcEffect->flag;\n        switch (flag) {"),
    "noSrcEffect": _B.replace("        const MatFXEffectData *srcEffect = &srcData->data[i];\n", "").replace("switch (srcEffect->flag)", "switch (srcData->data[i].flag)").replace("srcEffect->", "srcData->data[i]."),
}}

# fn_804A1A08 (the bump texture builder): retail's saved registers, from r31 down: height texture,
# base texture, base raster, height raster, height width and height, width, height, height image,
# image.
SYMBOLS["fn_804A1A08"] = "RwTexture *fn_804A1A08(RwTexture *baseTexture, RwTexture *heightTexture) {"
_a = _src.index(SYMBOLS["fn_804A1A08"])
_i = _src.index("{", _a + len(SYMBOLS["fn_804A1A08"]) - 1)
_d = 0
for _k in range(_i, len(_src)):
    if _src[_k] == "{": _d += 1
    elif _src[_k] == "}":
        _d -= 1
        if _d == 0: break
_B2 = _src[_i + 1:_k]
_decl_old = _B2[:_B2.index("    heightImage = fn_80487D08(")]
_rest = _B2[len(_decl_old):]
_others = """    RwRaster *raster;
    RwTexture *texture;
    s32 rasterWidth;
    s32 rasterHeight;
    s32 rasterDepth;
    s32 rasterFormat;
    s32 format;
    s32 addressing;
    s32 filter;
"""
_D = {"baseRaster": "    RwRaster *baseRaster;\n", "heightRaster": "    RwRaster *heightRaster;\n",
      "heightWidth": "    s32 heightWidth;\n", "heightHeight": "    s32 heightHeight;\n", "width": "    s32 width;\n",
      "height": "    s32 height;\n", "heightImage": "    RwImage *heightImage;\n", "image": "    RwImage *image;\n"}
_init = """
    heightRaster = heightTexture->raster;
    baseRaster = NULL;
    heightWidth = heightRaster->width;
    heightHeight = heightRaster->height;
"""
def _bt(order, init=_init):
    return "\n" + "".join(_D[x] for x in order) + _others + init + _rest
BODIES["fn_804A1A08"] = {
    "bt_retail": _bt(("baseRaster", "heightRaster", "heightWidth", "heightHeight", "width", "height", "heightImage", "image")),
    "bt_retail2": _bt(("baseRaster", "heightRaster", "heightWidth", "heightHeight", "width", "height", "heightImage", "image"),
                      "\n    baseRaster = NULL;\n    heightRaster = heightTexture->raster;\n    heightWidth = heightRaster->width;\n    heightHeight = heightRaster->height;\n"),
    "bt_src": _bt(("heightRaster", "baseRaster", "heightWidth", "heightHeight", "width", "height", "heightImage", "image")),
}

_base_o = ["baseRaster", "heightRaster", "heightWidth", "heightHeight", "width", "height", "image"]
for _pos in range(8):
    _o = list(_base_o)
    _o.insert(_pos, "heightImage")
    BODIES["fn_804A1A08"]["bt_hi%d" % _pos] = _bt(_o)
# the resampled image kept apart from the height image
_res_old = """        RwImage *resampled = fn_80487D08(width, height, 32);
        fn_80487E18(resampled);
        fn_8048A790(resampled, heightImage);
        fn_80487DB0(heightImage);
        heightImage = resampled;"""
if not (_res_old in _rest):
    pass

_rest2 = _rest.replace("        RwImage *resampled = fn_80487D08(width, height, 32);\n", "        resampled = fn_80487D08(width, height, 32);\n")
_D["resampled"] = "    RwImage *resampled;\n"
def _bt2(order, init=_init):
    return "\n" + "".join(_D[x] for x in order) + _others + init + _rest2
_o9 = ["baseRaster", "heightRaster", "heightWidth", "heightHeight", "width", "height", "heightImage", "image"]
for _pos in range(9):
    _o = list(_o9)
    _o.insert(_pos, "resampled")
    BODIES["fn_804A1A08"]["bt_rs%d" % _pos] = _bt2(_o)
