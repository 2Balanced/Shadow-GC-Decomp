"""Wave 43: fn_8043E0E8 under each optimizer pragma scoped to it (the lever that closed
Game/LightColli, StageCameraPostProcess, StageManager and ClumpUpdater this wave)."""
import os
_ns = {}
exec(open(os.path.join(os.path.dirname(__file__), "_w43_pragma_sweep.py"), encoding="utf-8").read(), _ns)
SRC = open("src/Game/gcaxSndPlayer.c", encoding="utf-8").read()
SCORE = ['fn_8043E0E8']
REPL = _ns["sweep"](SRC, 'GcaxPlayer *fn_8043E0E8(void) {')
