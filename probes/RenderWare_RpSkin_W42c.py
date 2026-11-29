"""Wave 42, RenderWare/RpSkin: fn_8044C8C0 in place (skin read through RpSkinGeometryGetSkin) with
the per-vertex j loop in an inline helper, locals in several orders."""
import itertools
SCORE = ["fn_8044C8C0"]
SRC = open("src/RenderWare/RpSkin.c", newline="").read().replace("\r\n", "\n")
GS = [("    if (fn_8044CCAC(geometry) == NULL) {\n        if (!fn_8047D868(stream, &numBones",
       "    skin = fn_8044CCAC(geometry);\n    if (skin == NULL) {\n        if (!fn_8047D868(stream, &numBones")]
a = SRC.index("        {\n        s32 isNew;\n        u8 bone;\n        u32 k;")
b = SRC.index("        fn_8044CCC0(geometry, skin);\n    } else {", a)
OLD = SRC[a:b]
SIG = "/* Atomic stream read callback: the skin chunk older files kept on the atomic. */\n"
LOOP = """    for (j = 0, shift = 0; j < skin->maxWeights; j++) {
        if (*weight != 0) {
            bone = (u8)(*index >> shift);
            numUsedBones = skin->numUsedBones;
            isNew = 1;
            for (k = 0; k < numUsedBones; k++) {
                if (bone == usedBones[k]) {
                    isNew = 0;
                    break;
                }
            }
            if (isNew) {
                usedBones[numUsedBones] = bone;
                skin->numUsedBones++;
            }
        }
        weight++;
        shift += 8;
    }
}

"""
DECL = {"j": "    u32 j;\n", "k": "    u32 k;\n", "bone": "    u8 bone;\n", "isNew": "    s32 isNew;\n",
        "shift": "    u32 shift;\n", "n": "    u32 numUsedBones;\n"}
OUTER = """        {
        u32 i;
        u8 *usedBones;
        const R2MatrixWeights *weights;
        const u32 *indices;

        weights = skin->weights;
        indices = skin->indices;
        usedBones = skin->usedBones;
        skin->numUsedBones = i = 0;
        for (; i < numVertices; i++) {
            CALL;
            weights++;
            indices++;
        }
        }
"""
REPL = {"gs": GS}
PARAMS = {
    "A": ("R2Skin *skin, u8 *usedBones, const u32 *weight, const u32 *index", "skin, usedBones, weights->w, indices"),
    "B": ("R2Skin *skin, const u32 *weight, const u32 *index, u8 *usedBones", "skin, weights->w, indices, usedBones"),
    "C": ("const u32 *weight, const u32 *index, u8 *usedBones, R2Skin *skin", "weights->w, indices, usedBones, skin"),
}
n = 0
for pk, (sig, args) in PARAMS.items():
    for order in (("shift", "n", "j", "k", "bone", "isNew"), ("n", "shift", "j", "k", "bone", "isNew"),
                  ("j", "k", "bone", "isNew", "shift", "n"), ("isNew", "bone", "k", "j", "shift", "n"),
                  ("n", "j", "k", "bone", "isNew", "shift"), ("shift", "j", "k", "bone", "isNew", "n")):
        name = "SkinVB%d" % n
        helper = "static inline void %s(%s) {\n%s\n%s" % (name, sig, "".join(DECL[o] for o in order), LOOP)
        REPL["v%d_%s_%s" % (n, pk, "-".join(order))] = GS + [(SIG, helper + SIG), (OLD, OUTER.replace("CALL", "%s(%s)" % (name, args)))]
        n += 1
