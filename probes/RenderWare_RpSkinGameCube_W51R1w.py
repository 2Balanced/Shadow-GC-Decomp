"""Wave 51 (R1): fn_8044EEAC rewritten after the world plugin's fn_8046B110."""
import os
SCORE = ["fn_8044EEAC"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpSkinGameCube.c"), encoding="utf-8").read()
_a = _src.index("u32 fn_8044EEAC(u32 *object, u32 *outObject, u32 *outValues) {")
_b = _src.index("u32 fn_8044F4D0(u32 *object, u32 *table) {")
FN = _src[_a:_b]
NEW = open(os.path.join(os.path.dirname(__file__), "..", "build", "t", "newEEAC.c"), encoding="utf-8").read()
CALL = "    fn_8044EEAC(object, &packedStorage, &valuesStorage);\n"
REPL = {"new": [(FN, NEW + "\n"), (CALL, "    fn_8044EEAC((R2Geometry *)object, (void **)&packedStorage, (void ***)&valuesStorage);\n")]}
