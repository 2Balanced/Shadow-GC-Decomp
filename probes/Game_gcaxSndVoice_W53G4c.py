"""Wave 53 (agent G4): fn_8043CA7C: sample address in three steps (W53G4b 'three') plus the byte-6 variants of W53G4."""
_g = {}
exec(open("probes/Game_gcaxSndVoice_W53G4.py", encoding="utf-8").read(), _g)
_h = {}
exec(open("probes/Game_gcaxSndVoice_W53G4b.py", encoding="utf-8").read(), _h)
SCORE = ["fn_8043CA7C"]
T = _h["REPL"]["three"]
REPL = {}
for k, v in _g["REPL"].items():
    REPL["t_" + k] = T + v
