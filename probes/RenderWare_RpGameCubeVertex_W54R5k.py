"""Wave 54 (R5): @N budget - what an unused copy of each static inline's definition costs."""
SCORE = ["fn_80465ED4"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
def grab(start, end):
    return src[src.index(start):src.index(end)]
DEFS = {
 "size": grab("static inline u32 rwElementSize(", "static inline s32 rwElementEqual("),
 "equal": grab("static inline s32 rwElementEqual(", "static inline u32 *rwAlloc("),
 "alloc": grab("static inline u32 *rwAlloc(", "/* Renumbers one index list"),
 "renum": grab("static inline void RenumberIndices(", "u16 **fn_80465CDC("),
 "links": grab("static inline s32 rwLinksEqual(", "/* descriptors is an array of 0x18-byte"),
}
ANCH = "u16 **fn_80465CDC("
REPL = {}
import re
for k, d in DEFS.items():
    m = re.search(r"static inline \w+ \**(\w+)\(", d)
    REPL["dup_" + k] = [(ANCH, d.replace(m.group(1), m.group(1) + "_dup") + ANCH)]
REPL["dup_empty"] = [(ANCH, "static inline void rwEmpty_dup(void) {}\n" + ANCH)]
REPL["dup_ret"] = [(ANCH, "static inline u32 rwRet_dup(u32 x) { return x + 1; }\n" + ANCH)]
