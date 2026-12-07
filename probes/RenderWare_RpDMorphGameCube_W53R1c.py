"""Wave 53 (R1): fn_80444E7C on all_run: the blend inlines' local order (expansion locals are
numbered upwards in declaration order; colsim wants v47 above 71)."""
SCORE = ["fn_80444E7C"]
_src = open("src/RenderWare/RpDMorphGameCube.c", "rb").read().decode().replace("\r\n", "\n")
FI = "    s32 first = 1;\n    u32 i;\n\n"
IF = "    u32 i;\n    s32 first = 1;\n\n"
P = _src.index("static inline s32 DMorphBlendPositions(")
N = _src.index("static inline s32 DMorphBlendNormals(")
E = _src.index("/* The pipeline's instance callback")
POS = _src[P:N]
NOR = _src[N:E]
REPL = {
 "pos": [(POS, POS.replace(FI, IF))],
 "nor": [(NOR, NOR.replace(FI, IF))],
 "both": [(POS, POS.replace(FI, IF)), (NOR, NOR.replace(FI, IF))],
}
