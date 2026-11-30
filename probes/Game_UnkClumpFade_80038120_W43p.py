"""Wave 43: fn_80038780 and fn_80038D24 under scoped optimizer pragmas (probes/_w43_pragmas.py)."""
import os
_h = {"__file__": ""}
exec(open(os.path.join(os.path.dirname(__file__), "_w43_pragmas.py"), encoding="utf-8").read(), _h)
SCORE = ["fn_80038780", "fn_80038D24"]
_src = open("src/Game/UnkClumpFade_80038120.cpp", encoding="utf-8").read()
REPL = {}
REPL.update(_h["variants"](_src, 'extern "C" RpMaterial *fn_80038780(RpMaterial *material, void *data) {', "m_"))
REPL.update(_h["variants"](_src, 'extern "C" RwFrame *fn_80038D24(RpClump *clump, s32 id) {', "d_"))
REPL.update(_h["variants"](_src, 'inline RwFrame *FindNodeFrame(RwFrame *frame, UnkNodeSearch_80038D24 *search) {', "f_"))
