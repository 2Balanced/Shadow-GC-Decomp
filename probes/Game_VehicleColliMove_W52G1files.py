"""Wave 52 (agent G1): whole-file variants of Game/VehicleColliMove.cpp (paths in $G1FILES,
comma-separated; written under build/t), scored on Settle."""
import os
SCORE = ["Settle__FRC5Vec3fRC5Vec3ff"]
_s = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "VehicleColliMove.cpp"),
          newline="").read().replace("\r\n", "\n")
REPL = {}
for f in os.environ.get("G1FILES", "").split(","):
    if f:
        REPL[os.path.basename(f)[:-4]] = [(_s, open(f, newline="").read().replace("\r\n", "\n"))]
