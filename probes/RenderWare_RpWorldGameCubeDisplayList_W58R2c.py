"""Wave 58 (R2): @N cost of each function of the unit (its body emptied)."""
SCORE = ["fn_8046E594"]
src = open("src/RenderWare/RpWorldGameCubeDisplayList.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
def empty(sig):
    a = src.index(sig)
    c = src.index("\n}\n", a) + 3
    b = src.index(") {\n", a) + 3
    return [(src, src[:b] + "\n}\n" + src[c:])]
REPL = {
 "e_D8C8": empty("void fn_8046D8C8(u16 *indices"),
 "e_DA24": empty("void fn_8046DA24(u16 *stripIndices"),
 "e_E3E0": empty("void fn_8046E3E0(u16 *indices"),
}
