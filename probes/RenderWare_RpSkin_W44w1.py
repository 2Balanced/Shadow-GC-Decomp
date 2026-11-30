"""Wave 44 (agent w1), RenderWare/RpSkin. fn_8044C8C0: the used-bone scan as an inline function (s6: hall_rev), the bone-matrix loop's
offset as a variable (s10: x_1_0 is zero rows on top of hall_rev with `indices` declared
second), the per-vertex helper's parameter, declaration and statement orders (s3).

Each section below is one table as it was run with the agent's one-process harness (the same
REPL shape tools/pprobe.py reads: name -> [(old, new), ...]). The anchors are the source as it
stood when the section was run; a section whose anchors are gone is skipped, not an error.
"""
import itertools

SRC = open("src/RenderWare/RpSkin.c", newline="").read().replace("\r\n", "\n")
REPL = {}
SCORE = []


def _section(name, text):
    ns = {"SRC": SRC, "itertools": itertools}
    try:
        exec(text, ns)
    except Exception:  # the section's anchors are no longer in the source
        return
    for key, pairs in ns.get("V", {}).items():
        REPL[name + "_" + key] = pairs
    for sym in ns.get("SYMS", []):
        if sym not in SCORE:
            SCORE.append(sym)


_section('s6', r'''
SYMS = ["fn_8044C8C0"]
SIG = "void *fn_8044C8C0(void *stream, s32 length, void *object, s32 offset, s32 size) {\n"
a = SRC.index(SIG)
BLK_A = SRC.index("        {\n        s32 isNew;\n        u8 bone;", a)
BLK_B = SRC.index("        fn_8044CCC0(geometry, skin);", BLK_A)
OLDBLK = SRC[BLK_A:BLK_B]
body = OLDBLK[len("        {\n"):-len("        }\n")]
body = "\n".join(l[4:] if l.startswith("    ") else l for l in body.split("\n"))
H = "/* The bones a skin's vertices use, in the order they are first met. */\nstatic inline void SkinFindUsedBones(R2Skin *skin, u32 numVertices) {\n" + body + "}\n\n"
V = {"hall": [(SIG, H + SIG), (OLDBLK, "        SkinFindUsedBones(skin, numVertices);\n")]}
DECLS = """    s32 isNew;
    u8 bone;
    u32 k;
    u32 j;
    u32 i;
    u8 *usedBones;
    const u32 *weight;
    u32 shift;
    const R2MatrixWeights *weights;
    u32 numUsedBones;
    const u32 *indices;
"""
assert DECLS in H
RD = "".join(l + "\n" for l in reversed(DECLS.strip("\n").split("\n")))
H2 = H.replace(DECLS, RD)
V["hall_rev"] = [(SIG, H2 + SIG), (OLDBLK, "        SkinFindUsedBones(skin, numVertices);\n")]
''')

_section('s10', r'''
SYMS = ["fn_8044C8C0"]
L = """        for (i = 0; i < skin->numBones; i++) {
            if (!fn_804810FC(stream, 12)) {
                return NULL;
            }
            if (!fn_8047D784(stream, &skin->matrices[i], sizeof(R2Matrix))) {
                return NULL;
            }
        }
"""
SIG = "void *fn_8044C8C0(void *stream, s32 length, void *object, s32 offset, s32 size) {\n"
a = SRC.index(SIG)
D = "    u32 numVertices;\n    u32 numBones;\n    u32 i;\n"
assert D in SRC[a:] and L in SRC[a:]
V = {}
for nm, d in [("io", D + "    u32 matrixOffset;\n"), ("oi", "    u32 numVertices;\n    u32 numBones;\n    u32 matrixOffset;\n    u32 i;\n")]:
    V["off_" + nm] = [(D, d), (L, L.replace("for (i = 0; i < skin->numBones; i++)", "for (i = 0, matrixOffset = 0; i < skin->numBones; i++, matrixOffset += sizeof(R2Matrix))").replace("&skin->matrices[i]", "(R2Matrix *)((u8 *)skin->matrices + matrixOffset)"))]
    V["off2_" + nm] = [(D, d), (L, L.replace("for (i = 0; i < skin->numBones; i++)", "for (matrixOffset = 0, i = 0; i < skin->numBones; matrixOffset += sizeof(R2Matrix), i++)").replace("&skin->matrices[i]", "(R2Matrix *)((u8 *)skin->matrices + matrixOffset)"))]
V["cnt_down"] = [(L, L.replace("for (i = 0; i < skin->numBones; i++)", "for (i = 0; i != skin->numBones; i++)"))]
V["skinvol"] = [(L, L.replace("&skin->matrices[i]", "skin->matrices + i"))]
V = {}
for init in ["i = 0, matrixOffset = 0", "matrixOffset = 0, i = 0"]:
    for inc in ["matrixOffset += sizeof(R2Matrix), i++", "i++, matrixOffset += sizeof(R2Matrix)"]:
        V["x_%d_%d" % (init.startswith("i"), inc.startswith("i"))] = [(D, D + "    u32 matrixOffset;\n"), (L, L.replace("for (i = 0; i < skin->numBones; i++)", "for (" + init + "; i < skin->numBones; " + inc + ")").replace("&skin->matrices[i]", "(R2Matrix *)((u8 *)skin->matrices + matrixOffset)"))]
''')

_section('s3', r'''
import itertools
SYMS = ["fn_8044C8C0"]
PD = {"s": "R2Skin *skin", "u": "u8 *usedBones", "w": "const R2MatrixWeights *weights", "i": "const u32 *indices"}
PA = {"s": "skin", "u": "usedBones", "w": "weights", "i": "indices"}
OLDSIG = """static inline void SkinVertexBones(R2Skin *skin, u8 *usedBones, const R2MatrixWeights *weights,
                                   const u32 *indices) {
"""
OLDCALL = "            SkinVertexBones(skin, usedBones, weights, indices);\n"
DL = {"i": "        u32 i;\n", "u": "        u8 *usedBones;\n", "w": "        const R2MatrixWeights *weights;\n", "x": "        const u32 *indices;\n"}
OLDD = DL["i"] + DL["u"] + DL["w"] + DL["x"]
ST = {"w": "        weights = skin->weights;\n", "x": "        indices = skin->indices;\n", "u": "        usedBones = skin->usedBones;\n"}
OLDS = ST["w"] + ST["x"] + ST["u"]
assert OLDSIG in SRC and OLDCALL in SRC and OLDD in SRC and OLDS in SRC
V = {}
for pp in itertools.permutations("suwi"):
    for dp in itertools.permutations("iuwx"):
        for sp in itertools.permutations("wxu"):
            r = []
            if "".join(pp) != "suwi":
                r.append((OLDSIG, "static inline void SkinVertexBones(" + ", ".join(PD[c] for c in pp) + ") {\n"))
                r.append((OLDCALL, "            SkinVertexBones(" + ", ".join(PA[c] for c in pp) + ");\n"))
            if "".join(dp) != "iuwx":
                r.append((OLDD, "".join(DL[c] for c in dp)))
            if "".join(sp) != "wxu":
                r.append((OLDS, "".join(ST[c] for c in sp)))
            V["p%s_d%s_s%s" % ("".join(pp), "".join(dp), "".join(sp))] = r
''')
