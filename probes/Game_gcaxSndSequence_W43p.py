"""Wave 43: fn_8043FDF8 under scoped optimizer pragmas (probes/_w43_pragmas.py)."""
import os
_h = {"__file__": ""}
exec(open(os.path.join(os.path.dirname(__file__), "_w43_pragmas.py"), encoding="utf-8").read(), _h)
SCORE = ["fn_8043FDF8"]
REPL = _h["variants"](open("src/Game/gcaxSndSequence.c", encoding="utf-8").read(), '''int fn_8043FDF8(GcaxPlayer *player, int bank, u32 id, u32 flags) {''')
