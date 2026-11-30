"""Wave 43: fn_80051850 under each optimizer pragma scoped to it (the lever that closed
Game/LightColli, StageCameraPostProcess, StageManager and ClumpUpdater this wave)."""
import os
_ns = {}
exec(open(os.path.join(os.path.dirname(__file__), "_w43_pragma_sweep.py"), encoding="utf-8").read(), _ns)
SRC = open("src/Game/RwSkeleton.cpp", encoding="utf-8").read()
SCORE = ['fn_80051850']
REPL = _ns["sweep"](SRC, 'extern "C" int fn_80051850(int event, void *param) {')
