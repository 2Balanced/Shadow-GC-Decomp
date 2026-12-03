"""Wave 51 (R5): fn_8046C0D4 with the mesh loop in an inline (W51r5 p_ok): declaration orders sampled."""
import random
SCORE = ["fn_8046C0D4"]
src = open("build/t/geo_pok.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
orig = open("src/RenderWare/RpGeometryGameCubeInstance.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
A = "#pragma opt_dead_assignments off\nRwResEntry *fn_8046C0D4("
FA = src.index("static inline void GeometryMeshLists(")
FB = src.index("#pragma opt_dead_assignments reset", FA)
F = src[FA:FB]
OA = orig.index(A)
OB = orig.index("#pragma opt_dead_assignments reset", OA)
OF = orig[OA:OB]
D0 = F.index("    RwGameCubeArrays arrays;\n")
D1 = F.index("\n\n", D0)
decls = F[D0:D1].split("\n")
fixed = decls[:2]
mov = decls[2:]
I0 = F.index("    u32 offset;\n    u32 k;\n")
random.seed(51)
REPL = {}
for n in range(300):
    m = mov[:]; random.shuffle(m)
    f = F[:D0] + "\n".join(fixed + m) + F[D1:]
    if n % 2:
        f = f.replace("    u32 offset;\n    u32 k;\n", "    u32 k;\n    u32 offset;\n", 1)
    REPL["s%d" % n] = [(OF, f)]
REPL["same"] = [(OF, F)]
