"""Wave 58 (R2): `#pragma opt_lifetimes off` scoped to single functions of the W58R2d inl_for source
(fn_8046DA24 register-blind 0, @631; retail @566): code of every function and the @N count."""
SCORE = ["fn_8046D8C8", "fn_8046DA24", "fn_8046E3E0", "fn_8046E594"]
src = open("build/t/inl_for.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
orig = open("src/RenderWare/RpWorldGameCubeDisplayList.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
def scoped(s, sig, p="opt_lifetimes"):
    a = s.rindex(sig)
    a = s.rindex("\n", 0, a) + 1
    b = s.index("\n}\n", a) + 3
    return s[:a] + "#pragma %s off\n" % p + s[a:b] + "#pragma %s reset\n" % p + s[b:]
SIGS = {"D8C8": "void fn_8046D8C8(u16 *indices", "DA24": "void fn_8046DA24(u16 *stripIndices", "E3E0": "void fn_8046E3E0(u16 *indices"}
REPL = {"base": [(orig, src)]}
for k, s in SIGS.items():
    REPL["lt_" + k] = [(orig, scoped(src, s))]
s3 = src
for s in SIGS.values():
    s3 = scoped(s3, s)
REPL["lt_all3"] = [(orig, s3)]
