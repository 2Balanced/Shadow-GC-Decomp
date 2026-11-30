"""Wave 43: csdLoader's open functions under scoped optimizer pragmas."""
import os
_h = {"__file__": ""}
exec(open(os.path.join(os.path.dirname(__file__), "_w43_pragmas.py"), encoding="utf-8").read(), _h)
SCORE = ["InterpolateHermite__Q24Chao3CSDFfPQ34Chao3CSD6CValuePCQ34Chao3CSD4SKeyPCQ34Chao3CSD4SKey",
         "DrawLayer__Q24Chao3CSDFPvPCQ34Chao3CSD10SLayerInfoRCQ34Chao3CSD27RCPtr<Q34Chao3CSD8CTexList>PvPQ34Chao3CSD6SLayer",
         "LoadFile__Q24Chao3CSDFPPvPUlPPvPUlPCvUl", "RelocateFile__Q24Chao3CSDFPPvPv",
         "DrawSprite__Q24Chao3CSDFPvPCQ34Chao3CSD9SCastInfoRCQ34Chao3CSD27RCPtr<Q34Chao3CSD8CTexList>PQ34Chao3CSD5SCast"]
_src = open("src/Game/csdLoader.cpp", encoding="utf-8").read()
REPL = {}
REPL.update(_h["variants"](_src, "void InterpolateHermite(float frame, CValue *out, const SKey *k0, const SKey *k1) {", "h_"))
REPL.update(_h["variants"](_src, "void DrawLayer(void *scene, const SLayerInfo *info, const RCPtr<CTexList> &texList, void *unused, SLayer *layer) {", "l_"))
REPL.update(_h["variants"](_src, "void LoadFile(void **project, u32 *projectSize, void **textures, u32 *texturesSize, const void *data, u32 size) {", "f_"))
REPL.update(_h["variants"](_src, "void RelocateFile(void **project, void *data) {", "r_"))
REPL.update(_h["variants"](_src, "void DrawSprite(void *scene, const SCastInfo *info, const RCPtr<CTexList> &texList, SCast *cast) {", "s_"))
