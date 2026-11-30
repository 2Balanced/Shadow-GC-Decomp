"""Wave 46 (agent r1): score the current source of the functions named in $R1_SCORE."""
import os
REPL = {}
for _s in os.environ.get("R1_SCORE", "").split(","):
    if _s:
        REPL[_s] = []
SCORE = [s for s in os.environ.get("R1_SCORE", "").split(",") if s]
