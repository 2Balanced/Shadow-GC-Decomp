"""Wave 43: fn_803349A0 under scoped optimizer pragmas (probes/_w43_pragmas.py)."""
import os
_h = {"__file__": ""}
exec(open(os.path.join(os.path.dirname(__file__), "_w43_pragmas.py"), encoding="utf-8").read(), _h)
SCORE = ["fn_803349A0"]
REPL = _h["variants"](open("src/Game/EggLastMechArea.cpp", encoding="utf-8").read(), '''extern "C" int fn_803349A0(UnkPart_80334C78 *part) {''')
