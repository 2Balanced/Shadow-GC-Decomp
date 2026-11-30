"""Wave 43: fn_801A3CE4 under each optimizer pragma scoped to it (the lever that closed
Game/LightColli, StageCameraPostProcess, StageManager and ClumpUpdater this wave)."""
import os
_ns = {}
exec(open(os.path.join(os.path.dirname(__file__), "_w43_pragma_sweep.py"), encoding="utf-8").read(), _ns)
SRC = open("src/Game/EnemyModel.cpp", encoding="utf-8").read()
SCORE = ['fn_801A3CE4']
REPL = _ns["sweep"](SRC, 'extern "C" void fn_801A3CE4(UnkModel_801A3E9C *model, int slot, const EnemyMotionTable *table,')
