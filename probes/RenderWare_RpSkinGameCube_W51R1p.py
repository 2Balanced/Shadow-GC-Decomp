"""Wave 51 (R1): fn_80450938 rewritten after the world plugin's fn_8046C0D4."""
import os
SCORE = ["fn_80450938"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpSkinGameCube.c"), encoding="utf-8").read()
_a = _src.index("R2ResEntry *fn_80450938(R2Geometry *geometry, void *owner, R2ResEntry **ownerRef) {")
FN = _src[_a:_src.index("\n}\n", _a) + 3]
NEW = open(os.path.join(os.path.dirname(__file__), "..", "build", "t", "new0938.c"), encoding="utf-8").read()
REPL = {"new": [(FN, NEW)]}
