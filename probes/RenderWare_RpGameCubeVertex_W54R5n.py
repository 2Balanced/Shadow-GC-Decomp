"""Wave 54 (R5): @N budget - where our source spends more compiler temporaries than retail
(retail's jump tables @165-167 for fn_80465ED4, ours @182-184; @349-353 vs @375-379)."""
SCORE = ["fn_80465ED4"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
def body(name):
    a = src.index(name)
    a = src.index("{", a)
    b = src.index("\n}\n", a) + 2
    return src[a:b]
B5 = body("u16 **fn_80465CDC(")
REPL = {
 "no5CDC": [(B5, ";")],
 "no5CDC_noRen": [(B5, ";"), (src[src.index("static inline void RenumberIndices("):src.index("u16 **fn_80465CDC(")], "")],
 "head": [(B5, ";"), (src[src.index("static inline void RenumberIndices("):src.index("u16 **fn_80465CDC(")], ""),
          (src[src.index("static inline u32 rwElementSize("):src.index("static inline s32 rwElementEqual(")], ""),
          (body("u32 *fn_80465ED4("), "{ switch (streams) { case 0: return 0; case 1: return descriptors; case 2: return 0; case 3: return 0; case 4: return descriptors; default: return 0; } }")],
}
