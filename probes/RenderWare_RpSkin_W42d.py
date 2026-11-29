"""Wave 42, RenderWare/RpSkin: fn_8044BDF0 (RpSkinCreate) with the used-bone scan in an inline
helper (retail starts the shift as a copy of the zeroed counter)."""
SCORE = ["fn_8044BDF0"]
SRC = open("src/RenderWare/RpSkin.c", newline="").read().replace("\r\n", "\n")
a = SRC.index("    if (numUsedBones == 0) {\n        s32 isNew;")
b = SRC.index("    if (!SkinAllocate(skin, numBones", a)
OLD = SRC[a:b]
SIG = "/* RpSkinCreate, with the used-bone list and the weight count worked out when not given. */\n"
BODY = """    for (i = 0; i < numVertices; i++) {
        for (j = 0; j < skin->maxWeights; j++) {
            if (weights[i].w[j] != 0) {
                bone = (u8)(indices[i] >> (j * 8));
                isNew = 1;
                for (k = 0; k < numUsedBones; k++) {
                    if (bone == usedBones[k]) {
                        isNew = 0;
                        break;
                    }
                }
                if (isNew) {
                    usedBones[numUsedBones] = bone;
                    numUsedBones++;
                }
            }
        }
    }
    return numUsedBones;
}

"""
D = {"i": "    u32 i;\n", "j": "    u32 j;\n", "k": "    u32 k;\n", "bone": "    u8 bone;\n",
     "isNew": "    s32 isNew;\n", "n": "    u32 numUsedBones = 0;\n"}
SIGS = {
    "A": ("R2Skin *skin, u32 numVertices, const R2MatrixWeights *weights, const u32 *indices, u8 *usedBones",
          "skin, numVertices, weights, indices, usedBones"),
    "B": ("u8 *usedBones, R2Skin *skin, u32 numVertices, const R2MatrixWeights *weights, const u32 *indices",
          "usedBones, skin, numVertices, weights, indices"),
    "C": ("u32 numVertices, const R2MatrixWeights *weights, const u32 *indices, R2Skin *skin, u8 *usedBones",
          "numVertices, weights, indices, skin, usedBones"),
}
ORDERS = [("n", "k", "j", "i", "bone", "isNew"), ("i", "j", "k", "bone", "isNew", "n"), ("n", "i", "j", "k", "bone", "isNew"),
          ("k", "i", "j", "bone", "isNew", "n"), ("isNew", "bone", "k", "j", "i", "n"), ("n", "isNew", "bone", "k", "j", "i"),
          ("n", "k", "i", "j", "bone", "isNew"), ("k", "n", "i", "j", "bone", "isNew")]
REPL = {"base": []}
cnt = 0
for sk, (sig, args) in SIGS.items():
    for order in ORDERS:
        name = "SkinUsed%d" % cnt
        helper = "static inline u32 %s(%s) {\n%s\n%s" % (name, sig, "".join(D[o] for o in order), BODY)
        REPL["v%d_%s_%s" % (cnt, sk, "-".join(order))] = [(SIG, helper + SIG), (OLD, "    if (numUsedBones == 0) {\n        numUsedBones = %s(%s);\n    }\n\n" % (name, args))]
        cnt += 1

for k in list(REPL):
    if k != "base":
        del REPL[k]
# count passed in and returned
BODYP = BODY
ORD2 = [("k", "j", "i", "bone", "isNew"), ("i", "j", "k", "bone", "isNew"), ("isNew", "bone", "k", "j", "i"),
        ("isNew", "bone", "j", "i", "k"), ("k", "i", "j", "bone", "isNew"), ("i", "j", "bone", "isNew", "k")]
for sk, (sig, args) in SIGS.items():
    for order in ORD2:
        for init in ("zero", "param"):
            name = "SkinUsedP%d" % cnt
            if init == "zero":
                s2 = sig + ", u32 numUsedBones"
                a2 = args + ", 0"
            else:
                s2 = sig + ", u32 numUsedBones"
                a2 = args + ", numUsedBones"
            helper = "static inline u32 %s(%s) {\n%s\n%s" % (name, s2, "".join(D[o] for o in order), BODYP)
            if init == "param":
                helper = helper.replace("    for (i = 0; i < numVertices; i++) {\n        for (j", "    numUsedBones = 0;\n    for (i = 0; i < numVertices; i++) {\n        for (j", 1)
            REPL["w%d_%s_%s_%s" % (cnt, sk, init, "-".join(order))] = [(SIG, helper + SIG), (OLD, "    if (numUsedBones == 0) {\n        numUsedBones = %s(%s);\n    }\n\n" % (name, a2))]
            cnt += 1

for k in list(REPL):
    if k != "base":
        del REPL[k]
VB = """    for (j = 0; j < skin->maxWeights; j++) {
        if (weights->w[j] != 0) {
            bone = (u8)(*index >> (j * 8));
            isNew = 1;
            for (k = 0; k < numUsedBones; k++) {
                if (bone == usedBones[k]) {
                    isNew = 0;
                    break;
                }
            }
            if (isNew) {
                usedBones[numUsedBones] = bone;
                numUsedBones++;
            }
        }
    }
    return numUsedBones;
}

"""
VSIG = {"A": "R2Skin *skin, const R2MatrixWeights *weights, const u32 *index, u8 *usedBones, u32 numUsedBones",
        "B": "u8 *usedBones, u32 numUsedBones, R2Skin *skin, const R2MatrixWeights *weights, const u32 *index"}
VARGS = {"A": "skin, &weights[i], &indices[i], usedBones, numUsedBones",
         "B": "usedBones, numUsedBones, skin, &weights[i], &indices[i]"}
for sk in VSIG:
    for order in (("k", "j", "bone", "isNew"), ("j", "k", "bone", "isNew"), ("isNew", "bone", "j", "k"), ("isNew", "bone", "k", "j")):
        for outer in ("isnew_first", "plain"):
            name = "SkinVB%d" % cnt
            helper = "static inline u32 %s(%s) {\n%s\n%s" % (name, VSIG[sk], "".join(D[o] for o in order), VB)
            call = ("    if (numUsedBones == 0) {\n        u32 i;\n\n        numUsedBones = 0;\n        for (i = 0; i < numVertices; i++) {\n"
                    "            numUsedBones = %s(%s);\n        }\n    }\n\n" % (name, VARGS[sk]))
            REPL["x%d_%s_%s_%s" % (cnt, sk, outer, "-".join(order))] = [(SIG, helper + SIG), (OLD, call)]
            cnt += 1
