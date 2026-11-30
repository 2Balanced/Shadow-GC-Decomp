"""Wave 44: the mechanism behind the CSD library's unpooled constants.  GC/2.7 gives a section a
pooled base ('...rodata.0') only when the first object the unit puts in it is not weak; with a weak
const object ahead of the first string or float constant every later constant is addressed on its
own, while .bss keeps its pool."""
SCORE = ["InitCast__Q24Chao3CSDFPv", "GetAttribute__Q24Chao3CSDFPQ34Chao3CSD6CValuelUlPCQ34Chao3CSD6CValue"]
A = "namespace Chao {\nnamespace CSD {\n"
REPL = {
    "weak_int": [(A, A + "__declspec(weak) extern const s32 kWeakFirst = 0;\n")],
    "inline_static": [(A, A + "inline const s32 *WeakFirst() { static const s32 k = 0; return &k; }\nconst s32 *UseWeakFirst() { return WeakFirst(); }\n")],
}
