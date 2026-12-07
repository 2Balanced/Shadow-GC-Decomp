"""Wave 53 (R5): fn_804A6CDC - which parts of the zero are needed (scoped pragma, u8 locals, swap)."""
SCORE = ["fn_804A6CDC"]
src = open("src/RenderWare/RpMultiTextureGameCube.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("void fn_804A6CDC(GcnStripTriangle")
b = src.index("\n}\n", a)
F = src[a:b]
DECL = "    u32 v0 = INDEX(i);\n    u8 v2;\n    u8 v1;\n"
SW = "            u8 swap = v1;\n            v1 = v2;\n            v2 = swap;\n"
C = "    u8 n1;\n    u8 n2;\n    u32 v0 = INDEX(i);\n    u32 v1;\n    u32 v2;\n"
def wrap(f, p):
    if not p:
        return [(F + "\n}\n", f + "\n}\n")]
    return [(F + "\n}\n", "#pragma %s off\n" % p + f + "\n}\n" + "#pragma %s reset\n" % p)]
def mk(decl=True, swap="b32", nxt="u32", fin="n", p="opt_dead_assignments"):
    f = F
    if decl:
        f = f.replace(DECL, C)
    if swap == "b32":
        f = f.replace(SW, "            u32 swap = v2;\n            v2 = v1;\n            v1 = swap;\n")
    elif swap == "a32":
        f = f.replace(SW, "            u32 swap = v1;\n            v1 = v2;\n            v2 = swap;\n")
    f = f.replace("u8 next =", "%s next =" % nxt)
    if fin == "n":
        f = f.replace("#undef INDEX\n", "#undef INDEX\n    n1 = v1;\n    n2 = v2;\n")
        for k in ("pos", "uv"):
            f = f.replace("%s + v1 *" % k, "%s + n1 *" % k).replace("%s + v2 *" % k, "%s + n2 *" % k)
    return wrap(f, p)
REPL = {
 "orig_pragma": wrap(F, "opt_dead_assignments"),
 "full": mk(),
 "nopragma": mk(p=None),
 "swapa": mk(swap="a32"),
 "swapu8": mk(swap="none"),
 "nextu8": mk(nxt="u8"),
 "prop": mk(p="opt_propagation"),
 "loopinv": mk(p="opt_loop_invariants"),
 "strength": mk(p="opt_strength_reduction"),
}
