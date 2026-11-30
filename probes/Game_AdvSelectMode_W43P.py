"""Wave 43: Screen::UpdateMap under each optimizer pragma scoped to it (the lever that closed
Game/LightColli, StageCameraPostProcess, StageManager and ClumpUpdater this wave)."""
import os
_ns = {}
exec(open(os.path.join(os.path.dirname(__file__), "_w43_pragma_sweep.py"), encoding="utf-8").read(), _ns)
SRC = open("src/Game/AdvSelectMode.cpp", encoding="utf-8").read()
SCORE = ['UpdateMap__Q37AdvReal10SelectMode6ScreenFb']
REPL = _ns["sweep"](SRC, 'void Screen::UpdateMap(bool keys) {')
