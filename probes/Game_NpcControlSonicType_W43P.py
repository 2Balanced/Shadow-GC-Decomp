"""Wave 43: NpcSonicType::UpdateAttack under each optimizer pragma scoped to it (the lever that closed
Game/LightColli, StageCameraPostProcess, StageManager and ClumpUpdater this wave)."""
import os
_ns = {}
exec(open(os.path.join(os.path.dirname(__file__), "_w43_pragma_sweep.py"), encoding="utf-8").read(), _ns)
SRC = open("src/Game/NpcControlSonicType.cpp", encoding="utf-8").read()
SCORE = ['UpdateAttack__Q233@unnamed@NpcControlSonicType_cpp@12NpcSonicTypeFf']
REPL = _ns["sweep"](SRC, 'void NpcSonicType::UpdateAttack(float dt) {')
