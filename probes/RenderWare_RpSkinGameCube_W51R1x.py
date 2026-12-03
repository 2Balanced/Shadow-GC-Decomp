"""Wave 51 (R1): fn_8044F9E4 rewritten after the world plugin's fn_8046B79C."""
import os
SCORE = ["fn_8044F9E4", "fn_8044F4D0", "fn_8044EEAC", "fn_80450938"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpSkinGameCube.c"), encoding="utf-8").read()
_a = _src.index("R2ResEntry *fn_8044F9E4(R2Geometry *geometry, void *owner, R2ResEntry **ownerRef) {\n")
_b = _src.index("\n}\n", _src.index("    return (R2ResEntry *)", _a)) + 3
FN = _src[_a:_b]
NEW = open(os.path.join(os.path.dirname(__file__), "..", "build", "t", "newF9E4.c"), encoding="utf-8").read()
REPL = {"new": [(FN, NEW), ("void *fn_80462E1C(void *geometry);\n", "void *fn_80462E1C();\n")]}
