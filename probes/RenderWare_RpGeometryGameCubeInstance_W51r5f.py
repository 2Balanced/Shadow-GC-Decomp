"""Wave 51 (R5): fn_8046C0D4 - colsim: the size copy (instSize) must be numbered above the inline
loop's counter: the instance data written by an inline function taking the size as a parameter."""
SCORE = ["fn_8046C0D4"]
orig = open("src/RenderWare/RpGeometryGameCubeInstance.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
E = open("build/t/geo_e.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
T0 = E.index("    instSize = size;\n    instData")
T1 = E.index("    fn_80394F2C();\n    return entry;\n}\n#pragma opt_dead_assignments reset")
TAIL = E[T0:T1]
A = "#pragma opt_dead_assignments off\nRwResEntry *fn_8046C0D4("
LOC = {"i": "    u8 *instData;\n", "h": "    RwGameCubeInstHeader *header;\n", "l": "    RwGameCubeDisplayList *lists;\n",
       "e": "    u32 end;\n", "d": "    u8 *data;\n", "k": "    u32 k;\n", "z": "    u32 listSize;\n"}
def v(order, sig, call):
    body = TAIL.replace("    instSize = size;\n", "").replace("&arrays", "arrays").replace("memset(instData, 0, size)", "memset(instData, 0, instSize)")
    inl = "static inline void GeometryInstanceData(%s) {\n%s\n%s}\n\n" % (sig, "".join(LOC[c] for c in order), body)
    f = E.replace(TAIL, call)
    for c in "ihledkz":
        f = f.replace(LOC[c], "", 1) if False else f
    # drop the caller's declarations of what moved into the inline (inside fn_8046C0D4 only)
    a = f.index(A); b = f.index("\n\n", a)
    decl = f[a:b]
    for c in order:
        decl = decl.replace(LOC[c], "")
    decl = decl.replace("    s32 instSize;\n", "")
    f = f[:a] + decl + f[b:]
    f = f.replace(A, inl + A)
    return [(orig, f)]
SIG = "RpGeometry *geom, RwGameCubeVtxDesc *desc, RwGameCubeArrays *arrays, u16 **indices, RwResEntry *entry, s32 instSize, u32 headerSize, u32 listsSize, u32 primitive"
CALL = "    GeometryInstanceData(geom, desc, &arrays, indices, entry, size, headerSize, listsSize, primitive);\n"
import random
random.seed(7)
REPL = {}
base = "ihledkz"
REPL["o0"] = v(base, SIG, CALL)
for n in range(30):
    p = list(base); random.shuffle(p); REPL["o" + "".join(p)] = v("".join(p), SIG, CALL)
