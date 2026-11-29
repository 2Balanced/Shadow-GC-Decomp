"""Wave 42, RenderWare/RpSkin: fn_8044C8C0, the used-bone scan's j loop in an inline function
(the shift then starts as a copy of the zeroed counter, as in retail)."""
SYMBOLS = {"fn_8044C8C0": "void *fn_8044C8C0(void *stream, s32 length, void *object, s32 offset, s32 size) {"}

HEAD = """    R2Atomic *atomic = (R2Atomic *)object;
    R2Skin *skin;
    R2Geometry *geometry = atomic->geometry;
    u32 numVertices;
    u32 numBones;
    u32 i;

    if (fn_8044CCAC(geometry) == NULL) {
        if (!fn_8047D868(stream, &numBones, sizeof(u32))) {
            return NULL;
        }
        numVertices = geometry->numVertices;
        skin = fn_8044BDF0(numVertices, numBones, numBones, 4, NULL, NULL, NULL);
        if (!fn_804810FC(stream, 4)) {
            return NULL;
        }
        if (!fn_8047D868(stream, skin->indices, numVertices * sizeof(u32))) {
            return NULL;
        }
        if (!fn_8047D784(stream, skin->weights, numVertices * sizeof(R2MatrixWeights))) {
            return NULL;
        }
        for (i = 0; i < skin->numBones; i++) {
            if (!fn_804810FC(stream, 12)) {
                return NULL;
            }
            if (!fn_8047D784(stream, &skin->matrices[i], sizeof(R2Matrix))) {
                return NULL;
            }
        }

        {
        u32 j;
        u32 i;
        const u32 *weight;
        const R2MatrixWeights *weights;

        weights = skin->weights;
        skin->maxWeights = 1;
        for (i = 0; i < numVertices; i++) {
            j = skin->maxWeights;
            weight = &weights->w[j];
            for (; j < 4; j++) {
                if (*weight == 0) {
                    break;
                }
                skin->maxWeights++;
                if (skin->maxWeights == 4) {
                    goto counted;
                }
                weight++;
            }
            weights++;
        }
        }
counted:
"""
TAIL = """        fn_8044CCC0(geometry, skin);
    } else {
        if (!fn_804810FC(stream, size)) {
            return NULL;
        }
    }
    return stream;
"""

# per-vertex inline helper; caller keeps the i loop
H1 = """static inline void SkinVertexBones(R2Skin *skin, u8 *usedBones, const R2MatrixWeights *weights,
                                   const u32 *indices) {
    s32 isNew;
    u8 bone;
    u32 k;
    u32 j;
    const u32 *weight;
    u32 shift;
    u32 numUsedBones;

    weight = &weights->w[0];
    for (j = 0, shift = 0; j < skin->maxWeights; j++) {
        if (*weight != 0) {
            bone = (u8)(*indices >> shift);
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
C1 = """        {
        u32 i;
        u8 *usedBones;
        const R2MatrixWeights *weights;
        const u32 *indices;

        weights = skin->weights;
        indices = skin->indices;
        usedBones = skin->usedBones;
        skin->numUsedBones = i = 0;
        for (; i < numVertices; i++) {
            SkinVertexBones(skin, usedBones, weights, indices);
            weights++;
            indices++;
        }
        }
"""
# helper with j*8 and w[j] indexing
H2 = """static inline void SkinVertexBones2(R2Skin *skin, u8 *usedBones, const R2MatrixWeights *weights,
                                   const u32 *indices) {
    s32 isNew;
    u8 bone;
    u32 k;
    u32 j;
    u32 numUsedBones;

    for (j = 0; j < skin->maxWeights; j++) {
        if (weights->w[j] != 0) {
            bone = (u8)(*indices >> (j * 8));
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
    }
}

"""
# whole scan inline, j*8 form
H3 = """static inline void SkinFindUsedBones(R2Skin *skin, u32 numVertices) {
    s32 isNew;
    u8 bone;
    u32 k;
    u32 j;
    u32 i;
    u8 *usedBones;
    const R2MatrixWeights *weights;
    u32 numUsedBones;
    const u32 *indices;

    weights = skin->weights;
    indices = skin->indices;
    usedBones = skin->usedBones;
    skin->numUsedBones = i = 0;
    for (; i < numVertices; i++) {
        for (j = 0; j < skin->maxWeights; j++) {
            if (weights->w[j] != 0) {
                bone = (u8)(*indices >> (j * 8));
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
        }
        weights++;
        indices++;
    }
}

"""
C3 = """        SkinFindUsedBones(skin, numVertices);
"""
# in place, j*8 form
C4 = """        {
        s32 isNew;
        u8 bone;
        u32 k;
        u32 j;
        u32 i;
        u8 *usedBones;
        const R2MatrixWeights *weights;
        u32 numUsedBones;
        const u32 *indices;

        weights = skin->weights;
        indices = skin->indices;
        usedBones = skin->usedBones;
        skin->numUsedBones = i = 0;
        for (; i < numVertices; i++) {
            for (j = 0; j < skin->maxWeights; j++) {
                if (weights->w[j] != 0) {
                    bone = (u8)(*indices >> (j * 8));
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
            }
            weights++;
            indices++;
        }
        }
"""
BODIES = {"fn_8044C8C0": {
    "v1": HEAD + C1 + TAIL,
    "v2": HEAD + C1.replace("SkinVertexBones(", "SkinVertexBones2(") + TAIL,
    "v3": HEAD + C3 + TAIL,
    "v4": HEAD + C4 + TAIL,
}}
XTRA = {"fn_8044C8C0": H1 + H2 + H3}

# whole scan inline, explicit weight/shift, locals declared in reverse of retail's register order
H5 = """static inline void SkinFindUsedBones5(R2Skin *skin, u32 numVertices) {
    const u32 *indices;
    u32 numUsedBones;
    const R2MatrixWeights *weights;
    u32 shift;
    const u32 *weight;
    u8 *usedBones;
    u32 i;
    u32 j;
    u32 k;
    u8 bone;
    s32 isNew;

    weights = skin->weights;
    indices = skin->indices;
    usedBones = skin->usedBones;
    skin->numUsedBones = i = 0;
    for (; i < numVertices; i++) {
        weight = &weights->w[0];
        for (j = 0, shift = 0; j < skin->maxWeights; j++) {
            if (*weight != 0) {
                bone = (u8)(*indices >> shift);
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
        weights++;
        indices++;
    }
}

"""
H6 = H5.replace("SkinFindUsedBones5", "SkinFindUsedBones6").replace("""    weights = skin->weights;
    indices = skin->indices;
    usedBones = skin->usedBones;
    skin->numUsedBones = i = 0;
    for (; i < numVertices; i++) {""", """    weights = skin->weights;
    indices = skin->indices;
    usedBones = skin->usedBones;
    skin->numUsedBones = 0;
    for (i = 0; i < numVertices; i++) {""")
XTRA["fn_8044C8C0"] += H5 + H6
BODIES["fn_8044C8C0"]["v5"] = HEAD + "        SkinFindUsedBones5(skin, numVertices);\n" + TAIL
BODIES["fn_8044C8C0"]["v6"] = HEAD + "        SkinFindUsedBones6(skin, numVertices);\n" + TAIL
for k in ("v1", "v2", "v3", "v4"):
    del BODIES["fn_8044C8C0"][k]

H7 = H5.replace("SkinFindUsedBones5", "SkinFindUsedBones7").replace("""    const u32 *indices;
    u32 numUsedBones;
""", """    u32 numUsedBones;
    const u32 *indices;
""")
MW = """static inline void SkinFindMaxWeights(R2Skin *skin, u32 numVertices) {
    u32 j;
    u32 i;
    const u32 *weight;
    const R2MatrixWeights *weights;

    weights = skin->weights;
    skin->maxWeights = 1;
    for (i = 0; i < numVertices; i++) {
        j = skin->maxWeights;
        weight = &weights->w[j];
        for (; j < 4; j++) {
            if (*weight == 0) {
                break;
            }
            skin->maxWeights++;
            if (skin->maxWeights == 4) {
                return;
            }
            weight++;
        }
        weights++;
    }
}

"""
MW2 = MW.replace("SkinFindMaxWeights", "SkinFindMaxWeights2").replace("""    u32 j;
    u32 i;
    const u32 *weight;
    const R2MatrixWeights *weights;
""", """    const R2MatrixWeights *weights;
    const u32 *weight;
    u32 i;
    u32 j;
""")
XTRA["fn_8044C8C0"] += H7 + MW + MW2
MWBLK_START = HEAD.index("        {\n        u32 j;")
HEADMW = HEAD[:MWBLK_START] + "        SkinFindMaxWeights(skin, numVertices);\n"
HEADMW2 = HEAD[:MWBLK_START] + "        SkinFindMaxWeights2(skin, numVertices);\n"
BODIES["fn_8044C8C0"]["v7"] = HEAD + "        SkinFindUsedBones7(skin, numVertices);\n" + TAIL
BODIES["fn_8044C8C0"]["v8"] = HEADMW + "        SkinFindUsedBones7(skin, numVertices);\n" + TAIL
BODIES["fn_8044C8C0"]["v9"] = HEADMW + "        SkinFindUsedBones5(skin, numVertices);\n" + TAIL
BODIES["fn_8044C8C0"]["v10"] = HEADMW2 + "        SkinFindUsedBones5(skin, numVertices);\n" + TAIL
BODIES["fn_8044C8C0"]["v11"] = HEADMW2 + "        SkinFindUsedBones7(skin, numVertices);\n" + TAIL
for k in ("v5", "v6"):
    del BODIES["fn_8044C8C0"][k]

B7 = BODIES["fn_8044C8C0"]["v7"]
for k in list(BODIES["fn_8044C8C0"]):
    if k != "v7":
        del BODIES["fn_8044C8C0"][k]
DECL = """    R2Atomic *atomic = (R2Atomic *)object;
    R2Skin *skin;
    R2Geometry *geometry = atomic->geometry;
    u32 numVertices;
    u32 numBones;
    u32 i;
"""
CALL = "        skin = fn_8044BDF0(numVertices, numBones, numBones, 4, NULL, NULL, NULL);\n"
V = BODIES["fn_8044C8C0"]
V["a"] = B7.replace(DECL, DECL.replace("    R2Skin *skin;\n", "")).replace(CALL, "        {\n        R2Skin *skin = fn_8044BDF0(numVertices, numBones, numBones, 4, NULL, NULL, NULL);\n").replace("        fn_8044CCC0(geometry, skin);\n", "        fn_8044CCC0(geometry, skin);\n        }\n")
V["b"] = B7.replace(DECL, """    R2Skin *skin;
    R2Atomic *atomic = (R2Atomic *)object;
    R2Geometry *geometry = atomic->geometry;
    u32 numVertices;
    u32 numBones;
    u32 i;
""")
V["d"] = B7.replace(DECL, """    R2Skin *skin;
    R2Geometry *geometry = ((R2Atomic *)object)->geometry;
    u32 numVertices;
    u32 numBones;
    u32 i;
""")
V["e"] = B7.replace(DECL, """    R2Atomic *atomic = (R2Atomic *)object;
    R2Skin *skin;
    R2Geometry *geometry;
    u32 numVertices;
    u32 numBones;
    u32 i;

    geometry = atomic->geometry;
""")
V["f"] = B7.replace(DECL, """    R2Atomic *atomic = (R2Atomic *)object;
    R2Skin *skin;
    R2Geometry *geometry = atomic->geometry;
    u32 numBones;
    u32 numVertices;
    u32 i;
""")
V["g"] = B7.replace(DECL, """    R2Atomic *atomic = (R2Atomic *)object;
    R2Skin *skin;
    R2Geometry *geometry = atomic->geometry;
    u32 numVertices;
    u32 i;
    u32 numBones;
""")
V["h"] = B7.replace(DECL, """    R2Atomic *atomic = (R2Atomic *)object;
    R2Skin *skin;
    R2Geometry *geometry = atomic->geometry;
    u32 i;
    u32 numVertices;
    u32 numBones;
""")
V["i"] = B7.replace("        numVertices = geometry->numVertices;\n" + CALL, "        skin = fn_8044BDF0(numVertices = geometry->numVertices, numBones, numBones, 4, NULL, NULL, NULL);\n")
V["j"] = B7.replace("""        for (i = 0; i < skin->numBones; i++) {
            if (!fn_804810FC(stream, 12)) {
                return NULL;
            }
            if (!fn_8047D784(stream, &skin->matrices[i], sizeof(R2Matrix))) {
                return NULL;
            }
        }""", """        for (i = 0; i < skin->numBones; i++) {
            if (!fn_804810FC(stream, 12)) {
                return NULL;
            }
            if (!fn_8047D784(stream, skin->matrices + i, sizeof(R2Matrix))) {
                return NULL;
            }
        }""")

for k in list(V):
    if k != "v7":
        del V[k]
SCAN = "        SkinFindUsedBones7(skin, numVertices);\n"
MWB = HEAD[MWBLK_START:]
V["noscan"] = B7.replace(SCAN, "")
V["nomw"] = B7.replace(MWB, "")
V["noboth"] = B7.replace(SCAN, "").replace(MWB, "")
V["nomat"] = B7.replace("""        for (i = 0; i < skin->numBones; i++) {
            if (!fn_804810FC(stream, 12)) {
                return NULL;
            }
            if (!fn_8047D784(stream, &skin->matrices[i], sizeof(R2Matrix))) {
                return NULL;
            }
        }""", "")
V["noelse"] = B7.replace("""    } else {
        if (!fn_804810FC(stream, size)) {
            return NULL;
        }
    }""", "    }")

for k in list(V):
    if k != "v7":
        del V[k]
GS = "    if (fn_8044CCAC(geometry) == NULL) {\n"
V["gs"] = B7.replace(GS, "    skin = fn_8044CCAC(geometry);\n    if (skin == NULL) {\n")
V["gs_mw2"] = V["gs"].replace(MWB, "        SkinFindMaxWeights2(skin, numVertices);\n")
V["gs_mw"] = V["gs"].replace(MWB, "        SkinFindMaxWeights(skin, numVertices);\n")

G = V["gs"]
for k in list(V):
    del V[k]
V["gs"] = G
def decl(order):
    names = {"a": "    R2Atomic *atomic = (R2Atomic *)object;\n", "s": "    R2Skin *skin;\n",
             "g": "    R2Geometry *geometry = atomic->geometry;\n", "n": "    u32 numVertices;\n",
             "b": "    u32 numBones;\n", "i": "    u32 i;\n"}
    return "".join(names[c] for c in order)
for order in ("asgnib", "asginb", "aisgnb", "asignb", "iasgnb", "asgbni", "asgbin", "sagnbi", "sagnib", "sagin b".replace(" ", "")):
    V["d_" + order] = G.replace(DECL, decl(order))
MATLOOP = """        for (i = 0; i < skin->numBones; i++) {
            if (!fn_804810FC(stream, 12)) {
                return NULL;
            }
            if (!fn_8047D784(stream, &skin->matrices[i], sizeof(R2Matrix))) {
                return NULL;
            }
        }"""
V["blk"] = G.replace(DECL, decl("asgnb")).replace(MATLOOP, "        {\n        u32 i;\n\n" + MATLOOP + "\n        }")
V["blk2"] = G.replace(MATLOOP, "        {\n        u32 i;\n\n" + MATLOOP + "\n        }")

for k in list(V):
    del V[k]
V["gs"] = G
CALL7 = "        SkinFindUsedBones7(skin, numVertices);\n"
# parameter order swapped
H8 = H7.replace("SkinFindUsedBones7(R2Skin *skin, u32 numVertices)", "SkinFindUsedBones8(u32 numVertices, R2Skin *skin)")
# returns the skin
H9 = H7.replace("static inline void SkinFindUsedBones7(R2Skin *skin, u32 numVertices)", "static inline R2Skin *SkinFindUsedBones9(R2Skin *skin, u32 numVertices)").replace("""        weights++;
        indices++;
    }
}
""", """        weights++;
        indices++;
    }
    return skin;
}
""")
# weights/indices/usedBones as parameters
H10 = """static inline void SkinFindUsedBones10(R2Skin *skin, u32 numVertices, const R2MatrixWeights *weights,
                                       const u32 *indices, u8 *usedBones) {
    u32 numUsedBones;
    u32 shift;
    const u32 *weight;
    u32 i;
    u32 j;
    u32 k;
    u8 bone;
    s32 isNew;

    skin->numUsedBones = i = 0;
    for (; i < numVertices; i++) {
        weight = &weights->w[0];
        for (j = 0, shift = 0; j < skin->maxWeights; j++) {
            if (*weight != 0) {
                bone = (u8)(*indices >> shift);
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
        weights++;
        indices++;
    }
}

"""
XTRA["fn_8044C8C0"] += H8 + H9 + H10
V["p8"] = G.replace(CALL7, "        SkinFindUsedBones8(numVertices, skin);\n")
V["p9"] = G.replace(CALL7, "        SkinFindUsedBones9(skin, numVertices);\n")
V["p10"] = G.replace(CALL7, "        SkinFindUsedBones10(skin, numVertices, skin->weights, skin->indices, skin->usedBones);\n")
V["p9b"] = G.replace(CALL7, "        fn_8044CCC0(geometry, SkinFindUsedBones9(skin, numVertices));\n").replace("""        fn_8044CCC0(geometry, skin);
    } else {""", """    } else {""")

for k in list(V):
    del V[k]
V["gs"] = G
MWBODY = """    weights = skin->weights;
    skin->maxWeights = 1;
    for (i = 0; i < numVertices; i++) {
        j = skin->maxWeights;
        weight = &weights->w[j];
        for (; j < 4; j++) {
            if (*weight == 0) {
                break;
            }
            skin->maxWeights++;
            if (skin->maxWeights == 4) {
                goto counted;
            }
            weight++;
        }
        weights++;
    }
counted:
"""
def combined(name, decls, mwdecl_first=True):
    body = H7[H7.index("    weights = skin->weights;\n    indices"):]
    return ("static inline void " + name + "(R2Skin *skin, u32 numVertices) {\n" + decls + "\n" + MWBODY + body)
D1 = """    const u32 *indices;
    u32 numUsedBones;
    const R2MatrixWeights *weights;
    u32 shift;
    const u32 *weight;
    u8 *usedBones;
    u32 i;
    u32 j;
    u32 k;
    u8 bone;
    s32 isNew;
"""
D2 = """    u32 numUsedBones;
    const u32 *indices;
    const R2MatrixWeights *weights;
    u32 shift;
    const u32 *weight;
    u8 *usedBones;
    u32 i;
    u32 j;
    u32 k;
    u8 bone;
    s32 isNew;
"""
XTRA["fn_8044C8C0"] += combined("SkinBones1", D1) + combined("SkinBones2", D2)
BASEG = G.replace(MWB, "")
V["c1"] = BASEG.replace(CALL7, "        SkinBones1(skin, numVertices);\n")
V["c2"] = BASEG.replace(CALL7, "        SkinBones2(skin, numVertices);\n")

for k in list(V):
    del V[k]
SCANBODY = H7[H7.index("    weights = skin->weights;\n    indices"):H7.rindex("}")]
def blocks(name, mwdecl, scandecl, outer=""):
    return ("static inline void " + name + "(R2Skin *skin, u32 numVertices) {\n" + outer +
            "    {\n" + mwdecl + "\n" + MWBODY.replace("counted:\n", "") + "    }\ncounted:\n    {\n" + scandecl + "\n" + SCANBODY + "    }\n}\n\n")
MWD1 = """    u32 j;
    u32 i;
    const u32 *weight;
    const R2MatrixWeights *weights;
"""
MWD2 = """    const R2MatrixWeights *weights;
    const u32 *weight;
    u32 i;
    u32 j;
"""
XTRA["fn_8044C8C0"] += blocks("SkinBlk1", MWD1, D2) + blocks("SkinBlk2", MWD2, D2) + blocks("SkinBlk3", MWD1, D1) + blocks("SkinBlk4", MWD2, D1)
for n in range(1, 5):
    V["blk%d" % n] = BASEG.replace(CALL7, "        SkinBlk%d(skin, numVertices);\n" % n)

for k in list(V):
    del V[k]
MWBODY_R = MWBODY.replace("weights", "mwWeights").replace("weight ", "mwWeight ").replace("weight++", "mwWeight++").replace("*weight", "*mwWeight").replace("(i ", "(mi ").replace("i++", "mi++").replace("i = 0", "mi = 0").replace("j = skin", "mj = skin").replace("[j]", "[mj]").replace("(; j", "(; mj").replace("j++", "mj++").replace("i < numVertices", "mi < numVertices")
def flat(name, mwdecl, scandecl, mwfirst=True):
    d = (mwdecl + scandecl) if mwfirst else (scandecl + mwdecl)
    return ("static inline void " + name + "(R2Skin *skin, u32 numVertices) {\n" + d + "\n" + MWBODY_R + SCANBODY + "}\n\n")
MWR1 = """    u32 mj;
    u32 mi;
    const u32 *mwWeight;
    const R2MatrixWeights *mwWeights;
"""
MWR2 = """    const R2MatrixWeights *mwWeights;
    const u32 *mwWeight;
    u32 mi;
    u32 mj;
"""
XTRA["fn_8044C8C0"] += flat("SkinFlat1", MWR1, D2) + flat("SkinFlat2", MWR2, D2) + flat("SkinFlat3", MWR1, D2, False) + flat("SkinFlat4", MWR2, D2, False)
for n in range(1, 5):
    V["flat%d" % n] = BASEG.replace(CALL7, "        SkinFlat%d(skin, numVertices);\n" % n)
MWBODY_R = MWBODY_R.replace("skin->mwWeights", "skin->weights")
XTRA["fn_8044C8C0"] = XTRA["fn_8044C8C0"][:XTRA["fn_8044C8C0"].index("static inline void SkinFlat1")]
XTRA["fn_8044C8C0"] += flat("SkinFlat1", MWR1, D2) + flat("SkinFlat2", MWR2, D2) + flat("SkinFlat3", MWR1, D2, False) + flat("SkinFlat4", MWR2, D2, False)
MWBODY_R = """    mwWeights = skin->weights;
    skin->maxWeights = 1;
    for (mi = 0; mi < numVertices; mi++) {
        mj = skin->maxWeights;
        mwWeight = &mwWeights->w[mj];
        for (; mj < 4; mj++) {
            if (*mwWeight == 0) {
                break;
            }
            skin->maxWeights++;
            if (skin->maxWeights == 4) {
                goto counted;
            }
            mwWeight++;
        }
        mwWeights++;
    }
counted:
"""
XTRA["fn_8044C8C0"] = XTRA["fn_8044C8C0"][:XTRA["fn_8044C8C0"].index("static inline void SkinFlat1")]
XTRA["fn_8044C8C0"] += flat("SkinFlat1", MWR1, D2) + flat("SkinFlat2", MWR2, D2) + flat("SkinFlat3", MWR1, D2, False) + flat("SkinFlat4", MWR2, D2, False)

for k in list(V):
    del V[k]
H7X = H7.replace("SkinFindUsedBones7", "SkinFindUsedBones7x").replace("    u32 numUsedBones;\n", "    u32 numUsedBones;\n    u32 unused;\n", 1)
H7Y = H7.replace("SkinFindUsedBones7", "SkinFindUsedBones7y").replace("    s32 isNew;\n", "    s32 isNew;\n    u32 unused;\n", 1)
H7Z = H7.replace("SkinFindUsedBones7", "SkinFindUsedBones7z").replace("    s32 isNew;\n", "    s32 isNew;\n    u32 unused;\n    u32 unused2;\n", 1)
XTRA["fn_8044C8C0"] += H7X + H7Y + H7Z
V["x"] = G.replace(CALL7, "        SkinFindUsedBones7x(skin, numVertices);\n")
V["y"] = G.replace(CALL7, "        SkinFindUsedBones7y(skin, numVertices);\n")
V["z"] = G.replace(CALL7, "        SkinFindUsedBones7z(skin, numVertices);\n")
V["o"] = G.replace(DECL, DECL + "    u32 unused;\n")
V["o2"] = G.replace(DECL, DECL + "    u32 unused;\n    u32 unused2;\n")

for k in list(V):
    del V[k]
import itertools
XTRA["fn_8044C8C0"] = XTRA["fn_8044C8C0"][:XTRA["fn_8044C8C0"].index("static inline void SkinFlat1")]
MWT = {"weights": ("const R2MatrixWeights *", "mwWeights"), "weight": ("const u32 *", "mwWeight"),
       "i": ("u32 ", "mi"), "j": ("u32 ", "mj")}
def mwbody(shared):
    t = MWBODY_R
    for v, (ty, alias) in MWT.items():
        if v in shared:
            t = t.replace(alias, v)
    return t
n = 0
for r in range(0, 5):
    for shared in itertools.combinations(["weights", "weight", "i", "j"], r):
        own = "".join("    %s%s;\n" % MWT[v] for v in ("weights", "weight", "i", "j") if v not in shared)
        for pos in ("pre", "post"):
            if not own and pos == "post":
                continue
            d = (own + D2) if pos == "pre" else (D2 + own)
            name = "SkinS%d" % n
            XTRA["fn_8044C8C0"] += ("static inline void " + name + "(R2Skin *skin, u32 numVertices) {\n" + d + "\n" + mwbody(shared) + SCANBODY + "}\n\n")
            V["s%d_%s_%s" % (n, "-".join(shared) or "none", pos)] = BASEG.replace(CALL7, "        %s(skin, numVertices);\n" % name)
            n += 1

for k in list(V):
    del V[k]
XTRA["fn_8044C8C0"] = XTRA["fn_8044C8C0"][:XTRA["fn_8044C8C0"].index("static inline void SkinS0")]
SD = {"numUsedBones": "    u32 numUsedBones;\n", "indices": "    const u32 *indices;\n",
      "weights": "    const R2MatrixWeights *weights;\n", "shift": "    u32 shift;\n",
      "weight": "    const u32 *weight;\n", "usedBones": "    u8 *usedBones;\n", "i": "    u32 i;\n",
      "j": "    u32 j;\n", "k": "    u32 k;\n", "bone": "    u8 bone;\n", "isNew": "    s32 isNew;\n"}
REST = ["shift", "weight", "usedBones", "i", "j", "k", "bone", "isNew"]
own = "    const u32 *mwWeight;\n    u32 mi;\n    u32 mj;\n"
n = 0
for perm in itertools.permutations(["numUsedBones", "indices", "weights"]):
    for pos in ("pre", "post"):
        d = "".join(SD[v] for v in list(perm) + REST)
        d = (own + d) if pos == "pre" else (d + own)
        name = "SkinP%d" % n
        XTRA["fn_8044C8C0"] += ("static inline void " + name + "(R2Skin *skin, u32 numVertices) {\n" + d + "\n" + mwbody(("weights",)) + SCANBODY + "}\n\n")
        V["p%d_%s_%s" % (n, "-".join(perm), pos)] = BASEG.replace(CALL7, "        %s(skin, numVertices);\n" % name)
        n += 1
# indices moved later
for where in ("shift", "weight", "usedBones", "i", "j", "k", "bone", "isNew"):
    rest = list(REST)
    rest.insert(rest.index(where) + 1, "indices")
    d = "".join(SD[v] for v in ["numUsedBones", "weights"] + rest) + own
    name = "SkinP%d" % n
    XTRA["fn_8044C8C0"] += ("static inline void " + name + "(R2Skin *skin, u32 numVertices) {\n" + d + "\n" + mwbody(("weights",)) + SCANBODY + "}\n\n")
    V["p%d_idx_after_%s" % (n, where)] = BASEG.replace(CALL7, "        %s(skin, numVertices);\n" % name)
    n += 1

for k in list(V):
    del V[k]
XTRA["fn_8044C8C0"] = XTRA["fn_8044C8C0"][:XTRA["fn_8044C8C0"].index("static inline void SkinP0")]
MWIN = MWB
assert MWIN.startswith("        {\n        u32 j;\n        u32 i;\n")
V["mwi1"] = G.replace(MWIN, MWIN.replace("        u32 i;\n", "", 1))
V["mwi2"] = G.replace(MWIN, MWIN.replace("        {\n        u32 j;\n        u32 i;\n        const u32 *weight;\n        const R2MatrixWeights *weights;\n\n", "        {\n        const R2MatrixWeights *weights;\n        const u32 *weight;\n        u32 j;\n\n", 1))
V["mwi3"] = G.replace(MWIN, MWIN.replace("        {\n        u32 j;\n        u32 i;\n        const u32 *weight;\n        const R2MatrixWeights *weights;\n\n", "        {\n        u32 j;\n        const u32 *weight;\n        const R2MatrixWeights *weights;\n\n", 1))
V["mwi4"] = G.replace(MWIN, MWIN.replace("        {\n        u32 j;\n        u32 i;\n        const u32 *weight;\n        const R2MatrixWeights *weights;\n\n", "        {\n        const u32 *weight;\n        u32 j;\n        const R2MatrixWeights *weights;\n\n", 1))
