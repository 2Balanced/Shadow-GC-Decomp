"""Wave 52 (R4): fn_8047832C as a wrapper round a static inline body (retail copies string,
indices, vertices and the base into new registers at the loop: inline parameters written to)."""
import os
SCORE = ["fn_8047832C"]
_o = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RtCharset.c"), encoding="utf-8").read().replace("\r\n", "\n")
SIG = """s32 fn_8047832C(const char *string, s32 length, RtCharset *charSet, s32 x, s32 y, RwIm2DVertex *vertices,
                u16 *indices, u16 base, RwBool hideSpaces) {"""
assert SIG in _o
A = _o.index(SIG)
E = _o.index("\n}\n", A) + 3
FN = _o[A:E]
WRAP = """s32 fn_8047832C(const char *string, s32 length, RtCharset *charSet, s32 x, s32 y, RwIm2DVertex *vertices,
                u16 *indices, u16 base, RwBool hideSpaces) {
    return CharsetBuildQuads(string, length, charSet, x, y, vertices, indices, base, hideSpaces);
}
"""
def inl(lt, bt):
    return "#pragma inline_max_size(2000)\n" + FN.replace(SIG, """static inline s32 CharsetBuildQuads(const char *string, %s length, RtCharset *charSet, s32 x, s32 y,
                                   RwIm2DVertex *vertices, u16 *indices, %s base, RwBool hideSpaces) {""" % (lt, bt)) + "\n" + WRAP
REPL = {"cur": []}
for lt in ("s32", "u32"):
    for bt in ("u16", "s32", "u32"):
        REPL["%s_%s" % (lt, bt)] = [(FN, inl(lt, bt))]
