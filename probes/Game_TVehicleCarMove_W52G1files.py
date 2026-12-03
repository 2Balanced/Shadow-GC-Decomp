"""Wave 52 (agent G1): whole-file variants of Game/TVehicleCarMove.cpp (paths in $G1FILES,
comma-separated; written under build/t), scored on UpdateModel."""
import os
SCORE = ["UpdateModel__Q27Vehicle15TVehicleCarMoveFv"]
_s = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "TVehicleCarMove.cpp"),
          newline="").read().replace("\r\n", "\n")
REPL = {}
for f in os.environ.get("G1FILES", "").split(","):
    if f:
        REPL[os.path.basename(f)[:-4]] = [(_s, open(f, newline="").read().replace("\r\n", "\n"))]
