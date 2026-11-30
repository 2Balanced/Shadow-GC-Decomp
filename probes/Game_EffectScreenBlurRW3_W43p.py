"""Wave 43: Draw__22UnkScreenBlur_8042DA00Fv under scoped optimizer pragmas (probes/_w43_pragmas.py)."""
import os
_h = {"__file__": ""}
exec(open(os.path.join(os.path.dirname(__file__), "_w43_pragmas.py"), encoding="utf-8").read(), _h)
SCORE = ["Draw__22UnkScreenBlur_8042DA00Fv"]
REPL = _h["variants"](open("src/Game/EffectScreenBlurRW3.cpp", encoding="utf-8").read(), '''void UnkScreenBlur_8042DA00::Draw() {''')
