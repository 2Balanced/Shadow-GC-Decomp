"""Wave 52 (R2): fn_8046D4C8 - its twin fn_8046C0D4's lever: the tail as an inline whose own locals
are the counter, the size copy, the mesh offset and the mesh indices, in that order."""
SCORE = ["fn_8046D4C8"]
orig = open("src/RenderWare/RpWorldSectorGameCubeInstance.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
A = orig.index("#pragma opt_dead_assignments off\nRwResEntry *fn_8046D4C8(")
B = orig.index("#pragma opt_dead_assignments reset\n", A) + len("#pragma opt_dead_assignments reset\n")
def V(name, *pairs):
    f = open("build/t/%s.txt" % name).read()
    for a, b in pairs:
        assert a in f, a
        f = f.replace(a, b, 1)
    return [(orig, orig[:A] + f + orig[B:])]
REPL = {"v1": V("d4c8_v1")}
