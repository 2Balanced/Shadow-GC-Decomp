"""Wave 43: fn_8003CEF8 under scoped optimizer pragmas."""
import os
_h = {"__file__": ""}
exec(open(os.path.join(os.path.dirname(__file__), "_w43_pragmas.py"), encoding="utf-8").read(), _h)
SCORE = ["fn_8003CEF8"]
REPL = _h["variants"](open("src/Game/TPjsCsd.cpp", encoding="utf-8").read(), 'extern "C" bool fn_8003CEF8(UnkCsdSceneSet_8003D5D8 *set, UnkCsdHandle_80042DF0 list, const char *const *names,')
