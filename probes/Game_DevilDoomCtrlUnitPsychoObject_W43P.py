"""Wave 43: PsychoObjectControl::Tick under each optimizer pragma scoped to it (the lever that closed
Game/LightColli, StageCameraPostProcess, StageManager and ClumpUpdater this wave)."""
import os
_ns = {}
exec(open(os.path.join(os.path.dirname(__file__), "_w43_pragma_sweep.py"), encoding="utf-8").read(), _ns)
SRC = open("src/Game/DevilDoomCtrlUnitPsychoObject.cpp", encoding="utf-8").read()
SCORE = ['Tick__37DevilDoomCtrlUnit_PsychoObjectControlFf']
REPL = _ns["sweep"](SRC, 'int DevilDoomCtrlUnit_PsychoObjectControl::Tick(float dt) {')
