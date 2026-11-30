"""Wave 43, RenderWare/RpDMorphGameCube: fn_80444E7C with each stream in an inline function."""
SCORE = ["fn_80444E7C"]
SRC = open("src/RenderWare/RpDMorphGameCube.c", newline="").read().replace("\r\n", "\n")
a = SRC.index("static inline u32 DMorphPositionsGQR(")
b = SRC.index("/* The pipeline's render callback. */")
NEW = open("build/t/dm_sections.c").read()
REPL = {"sec": [(SRC[a:b], NEW)]}
REPL["sec_ims"] = [(SRC[a:b], "#pragma inline_max_size(4096)\n" + NEW)]
REPL["sec_ims2"] = [(SRC[a:b], "#pragma inline_max_size(1000)\n#pragma inline_max_total_size(10000)\n" + NEW)]
