"""Wave 43: GiGameOver's constructor under each optimizer pragma scoped to it (the lever that closed
Game/LightColli, StageCameraPostProcess, StageManager and ClumpUpdater this wave)."""
import os
_ns = {}
exec(open(os.path.join(os.path.dirname(__file__), "_w43_pragma_sweep.py"), encoding="utf-8").read(), _ns)
SRC = open("src/Game/GiGameOver.cpp", encoding="utf-8").read()
SCORE = ['__ct__10GiGameOverFP4Task']
REPL = _ns["sweep"](SRC, 'GiGameOver::GiGameOver(Task *parent) : Task(parent) {')
