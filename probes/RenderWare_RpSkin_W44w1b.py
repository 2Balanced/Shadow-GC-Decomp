"""Wave 44 (agent w1), RenderWare/RpSkin. fn_8044BDF0 (RpSkinCreate), open at 33 rows: the scan as an inline function returning the count
(s11, s13), taking it by pointer (s15), per vertex (s18), the whole function inline behind a
wrapper (s16), the shift's types in place (s19).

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


_section('s11', r'''
SYMS = ["fn_8044BDF0"]
SIG = "R2Skin *fn_8044BDF0(u32 numVertices, u32 numBones, u32 numUsedBones, u32 maxWeights,\n"
a = SRC.index(SIG)
A = SRC.index("    if (numUsedBones == 0) {\n        s32 isNew;", a)
B = SRC.index("    if (!SkinAllocate(skin, numBones", A)
OLD = SRC[A:B]
def helper(style, decls, ret=True):
    d = "".join("    %s;\n" % x for x in decls)
    if style == "idx":
        body = """    numUsedBones = 0;
    for (i = 0; i < numVertices; i++) {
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
"""
    else:
        body = """    numUsedBones = 0;
    for (i = 0; i < numVertices; i++) {
        weight = &weights->w[0];
        for (j = 0, shift = 0; j < skin->maxWeights; j++) {
            if (*weight != 0) {
                bone = (u8)(*indices >> shift);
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
            weight++;
            shift += 8;
        }
        weights++;
        indices++;
    }
    return numUsedBones;
"""
    return ("static inline u32 SkinCollectUsedBones(R2Skin *skin, u32 numVertices, const R2MatrixWeights *weights,\n"
            "                                       const u32 *indices, u8 *usedBones) {\n" + d + "\n" + body + "}\n\n")
CALL = "    if (numUsedBones == 0) {\n        numUsedBones = SkinCollectUsedBones(skin, numVertices, weights, indices, usedBones);\n    }\n\n"
DI = ["s32 isNew", "u8 bone", "u32 j", "u32 i", "u32 k", "u32 numUsedBones"]
DP = ["s32 isNew", "u8 bone", "u32 k", "u32 j", "u32 i", "const u32 *weight", "u32 shift", "u32 numUsedBones"]
V = {
 "idx": [(SIG, helper("idx", DI) + SIG), (OLD, CALL)],
 "idx_r": [(SIG, helper("idx", DI[::-1]) + SIG), (OLD, CALL)],
 "ptr": [(SIG, helper("ptr", DP) + SIG), (OLD, CALL)],
 "ptr_r": [(SIG, helper("ptr", DP[::-1]) + SIG), (OLD, CALL)],
}
''')

_section('s13', r'''
import itertools
SYMS = ["fn_8044BDF0"]
SIG = "R2Skin *fn_8044BDF0(u32 numVertices, u32 numBones, u32 numUsedBones, u32 maxWeights,\n"
a = SRC.index(SIG)
A = SRC.index("    if (numUsedBones == 0) {\n        s32 isNew;", a)
B = SRC.index("    if (!SkinAllocate(skin, numBones", A)
OLD = SRC[A:B]
SCAN_I = """for (i = 0; i < numVertices; i++) {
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
"""
SCAN_P = """for (i = 0; i < numVertices; i++) {
        weight = &weights->w[0];
        for (j = 0, shift = 0; j < skin->maxWeights; j++) {
            if (*weight != 0) {
                bone = (u8)(*indices >> shift);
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
            weight++;
            shift += 8;
        }
        weights++;
        indices++;
    }
"""
DI = ["u32 k", "u32 i", "u32 j", "u8 bone", "s32 isNew"]
DP = ["u32 shift", "const u32 *weight", "u32 k", "u32 i", "u32 j", "u8 bone", "s32 isNew"]
PARAMS = {"s": ("R2Skin *skin", "skin"), "n": ("u32 numVertices", "numVertices"), "w": ("const R2MatrixWeights *weights", "weights"),
          "x": ("const u32 *indices", "indices"), "u": ("u8 *usedBones", "usedBones"), "c": ("u32 numUsedBones", "numUsedBones")}
def mk(style, porder, inner_if):
    d = "".join("    %s;\n" % x for x in (DI if style == "i" else DP))
    scan = SCAN_I if style == "i" else SCAN_P
    if inner_if:
        body = "    if (numUsedBones == 0) {\n        numUsedBones = 0;\n    " + scan.replace("\n    ", "\n        ").rstrip(" ") + "    }\n    return numUsedBones;\n"
        call = "    numUsedBones = SkinCollectUsedBones(%s);\n\n" % ", ".join(PARAMS[c][1] for c in porder)
    else:
        body = "    numUsedBones = 0;\n    " + scan + "    return numUsedBones;\n"
        call = "    if (numUsedBones == 0) {\n        numUsedBones = SkinCollectUsedBones(%s);\n    }\n\n" % ", ".join(PARAMS[c][1] for c in porder)
    h = "static inline u32 SkinCollectUsedBones(%s) {\n" % ", ".join(PARAMS[c][0] for c in porder) + d + "\n" + body + "}\n\n"
    return [(SIG, h + SIG), (OLD, call)]
V = {}
for style in "ip":
    for inner in (0, 1):
        for po in ["snwxuc", "csnwxu", "snwxcu", "uxwnsc", "cuxwns", "nwxucs", "swxunc", "suwxnc"]:
            V["%s%d_%s" % (style, inner, po)] = mk(style, po, inner)
''')

_section('s15', r'''
SYMS = ["fn_8044BDF0"]
SIG = "R2Skin *fn_8044BDF0(u32 numVertices, u32 numBones, u32 numUsedBones, u32 maxWeights,\n"
a = SRC.index(SIG)
A = SRC.index("    if (numUsedBones == 0) {\n        s32 isNew;", a)
B = SRC.index("    if (!SkinAllocate(skin, numBones", A)
OLD = SRC[A:B]
def mk(decls, cnt):
    d = "".join("    %s;\n" % x for x in decls)
    body = """    %(c)s = 0;
    for (i = 0; i < numVertices; i++) {
        for (j = 0; j < skin->maxWeights; j++) {
            if (weights[i].w[j] != 0) {
                bone = (u8)(indices[i] >> (j * 8));
                isNew = 1;
                for (k = 0; k < %(c)s; k++) {
                    if (bone == usedBones[k]) {
                        isNew = 0;
                        break;
                    }
                }
                if (isNew) {
                    usedBones[%(c)s] = bone;
                    %(c)s++;
                }
            }
        }
    }
""" % {"c": cnt}
    return ("static inline void SkinCollectUsedBones(R2Skin *skin, u32 numVertices, const R2MatrixWeights *weights,\n"
            "                                        const u32 *indices, u8 *usedBones, u32 *numUsedBones) {\n" + d + "\n" + body + "}\n\n")
CALL = "    if (numUsedBones == 0) {\n        SkinCollectUsedBones(skin, numVertices, weights, indices, usedBones, &numUsedBones);\n    }\n\n"
DI = ["s32 isNew", "u8 bone", "u32 j", "u32 i", "u32 k"]
V = {
 "p": [(SIG, mk(DI, "*numUsedBones") + SIG), (OLD, CALL)],
 "p_r": [(SIG, mk(DI[::-1], "*numUsedBones") + SIG), (OLD, CALL)],
 "p_r2": [(SIG, mk(["u32 k", "u32 i", "u32 j", "u8 bone", "s32 isNew"], "(*numUsedBones)") + SIG), (OLD, CALL)],
}
''')

_section('s18', r'''
import itertools
SYMS = ["fn_8044BDF0"]
SIG = "R2Skin *fn_8044BDF0(u32 numVertices, u32 numBones, u32 numUsedBones, u32 maxWeights,\n"
a = SRC.index(SIG)
A = SRC.index("    if (numUsedBones == 0) {\n        s32 isNew;", a)
B = SRC.index("    if (!SkinAllocate(skin, numBones", A)
OLD = SRC[A:B]
def helper(style, decls):
    d = "".join("    %s;\n" % x for x in decls)
    if style == "i":
        body = """    for (j = 0; j < skin->maxWeights; j++) {
        if (weights->w[j] != 0) {
            bone = (u8)(index >> (j * 8));
"""
        tail = "    }\n"
        sig = "u32 index"
    else:
        body = """    weight = &weights->w[0];
    for (j = 0, shift = 0; j < skin->maxWeights; j++) {
        if (*weight != 0) {
            bone = (u8)(index >> shift);
"""
        tail = "        weight++;\n        shift += 8;\n    }\n"
        sig = "u32 index"
    mid = """            isNew = 1;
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
"""
    return ("static inline u32 SkinAddVertexBones(R2Skin *skin, u8 *usedBones, u32 numUsedBones,\n"
            "                                     const R2MatrixWeights *weights, " + sig + ") {\n" + d + "\n" + body + mid + tail + "    return numUsedBones;\n}\n\n")
C_IDX = """    if (numUsedBones == 0) {
        u32 i;

        numUsedBones = 0;
        for (i = 0; i < numVertices; i++) {
            numUsedBones = SkinAddVertexBones(skin, usedBones, numUsedBones, &weights[i], indices[i]);
        }
    }

"""
DI = ["s32 isNew", "u8 bone", "u32 j", "u32 k"]
DP = ["s32 isNew", "u8 bone", "u32 j", "u32 k", "const u32 *weight", "u32 shift"]
V = {
 "vi": [(SIG, helper("i", DI) + SIG), (OLD, C_IDX)],
 "vi_r": [(SIG, helper("i", DI[::-1]) + SIG), (OLD, C_IDX)],
 "vp": [(SIG, helper("p", DP) + SIG), (OLD, C_IDX)],
 "vp_r": [(SIG, helper("p", DP[::-1]) + SIG), (OLD, C_IDX)],
}
''')

_section('s16', r'''
SYMS = ["fn_8044BDF0"]
SIG = "R2Skin *fn_8044BDF0(u32 numVertices, u32 numBones, u32 numUsedBones, u32 maxWeights,\n                    const R2MatrixWeights *weights, const u32 *indices, const R2Matrix *matrices) {\n"
assert SIG in SRC
NEWSIG = "static inline R2Skin *SkinCreate(u32 numVertices, u32 numBones, u32 numUsedBones, u32 maxWeights,\n                                 const R2MatrixWeights *weights, const u32 *indices, const R2Matrix *matrices) {\n"
a = SRC.index(SIG)
e = SRC.index("\n}\n", a) + 3
WRAP = "\n" + SIG + "    return SkinCreate(numVertices, numBones, numUsedBones, maxWeights, weights, indices, matrices);\n}\n"
BODY = SRC[a:e]
D2 = "        s32 isNew;\n        u8 bone;\n        u32 j;\n        u32 i;\n        u32 k;\n"
assert D2 in BODY
V = {
 "wrap": [(BODY, BODY.replace(SIG, NEWSIG) + WRAP)],
 "wrap_r": [(BODY, BODY.replace(SIG, NEWSIG).replace(D2, "        u32 k;\n        u32 i;\n        u32 j;\n        u8 bone;\n        s32 isNew;\n") + WRAP)],
}
''')

_section('s19', r'''
SYMS = ["fn_8044BDF0"]
SIG = "R2Skin *fn_8044BDF0(u32 numVertices, u32 numBones, u32 numUsedBones, u32 maxWeights,\n"
a = SRC.index(SIG)
D = "        s32 isNew;\n        u8 bone;\n        u32 j;\n        u32 i;\n        u32 k;\n"
E = "                    bone = (u8)(indices[i] >> (j * 8));\n"
assert D in SRC[a:] and E in SRC[a:]
V = {}
for jt in ["u32", "s32", "u8", "u16", "int", "unsigned"]:
    for nm, ex in [("m", "(j * 8)"), ("s", "(j << 3)"), ("m2", "(8 * j)"), ("c", "((u32)j * 8)"), ("cs", "((s32)j * 8)")]:
        V[jt + "_" + nm] = [(D, D.replace("u32 j;", jt + " j;")), (E, E.replace("(j * 8)", ex))]
''')
