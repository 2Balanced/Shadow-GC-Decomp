"""Wave 43: TPjsEventActionManager::FindScenes under each optimizer pragma scoped to it (the lever that closed
Game/LightColli, StageCameraPostProcess, StageManager and ClumpUpdater this wave)."""
import os
_ns = {}
exec(open(os.path.join(os.path.dirname(__file__), "_w43_pragma_sweep.py"), encoding="utf-8").read(), _ns)
SRC = open("src/Game/PjsEventActionManager.cpp", encoding="utf-8").read()
SCORE = ['FindScenes__22TPjsEventActionManagerFv']
REPL = _ns["sweep"](SRC, 'void TPjsEventActionManager::FindScenes() {')
