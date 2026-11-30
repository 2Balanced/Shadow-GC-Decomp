"""Wave 44 (w5): fn_804A62E4 round 2: the set-up as an inline function of its own (its parameters
are new variables, made in its parameter order; its arrays are laid out ascending, so they are
declared in reverse)."""
import os, itertools
SCORE = ["fn_804A62E4"]
_p = os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpMultiTextureGameCubeRender.c")
_src = open(_p, encoding="utf-8", newline="").read().replace("\r\n", "\n")
SIG = "u8 *fn_804A62E4(u8 *instance, u32 numTextures, u8 *textureFlags, RwMatrix *matrix) {"
_a = _src.index(SIG)
_b = _src.index("\n}\n", _a) + 3
OLD = _src[_a:_b]
ARR = ["    RwMatrix product;\n", "    f32 envMtx[3][4]; /* the 2x4 environment matrix in a 3x4 buffer, as retail's frame has it */\n",
       "    RwMatrix sourceMtx;\n", "    f32 rwMtx[3][4];\n", "    f32 texMtx[3][4];\n", "    RwMatrix indSourceMtx;\n",
       "    f32 indMtx[2][3];\n", "    GcnMatSettings settings;\n", "    s8 coordMap[8];\n"]
BODYDECL = "    GcnMatInstanceBody *body = (GcnMatInstanceBody *)fn_804A60D0(instance);\n"
REST = OLD[OLD.index("    s32 colorChannel;\n"):OLD.index("    return instance;\n")]
REST = REST.replace("                rwMtx[0][3] = rwMtx[1][3] = rwMtx[2][3] = 0.0f;\n", "                rwMtx[0][3] = 0.0f;\n                rwMtx[1][3] = 0.0f;\n                rwMtx[2][3] = 0.0f;\n")
P = {"b": "GcnMatInstanceBody *body", "t": "u8 *textureFlags", "m": "RwMatrix *matrix", "i": "u8 *instance"}
A = {"b": "body", "t": "textureFlags", "m": "matrix", "i": "instance"}
REPL = {}
for rev in (0, 1):
    arr = "".join(reversed(ARR) if rev else ARR)
    for perm in itertools.permutations("btm"):
        inl = "static inline void GcnMatApply(" + ", ".join(P[c] for c in perm) + ") {\n" + arr + REST + "}\n\n"
        fn = SIG + "\n" + BODYDECL + "\n    GcnMatApply(" + ", ".join(A[c] for c in perm) + ");\n    return instance;\n}\n"
        REPL["out%d_%s" % (rev, "".join(perm))] = [(OLD, inl + fn)]
        fn2 = SIG + "\n    GcnMatApply(" + ", ".join(A[c] for c in perm) + ");\n    return instance;\n}\n"
        inl2 = "static inline void GcnMatApply(" + ", ".join(P[c] for c in perm) + ") {\n" + arr + REST + "}\n\n"
        REPL["arg%d_%s" % (rev, "".join(perm))] = [(OLD, inl2 + fn2.replace("GcnMatApply(" + ", ".join(A[c] for c in perm) + ")", "GcnMatApply(" + ", ".join("(GcnMatInstanceBody *)fn_804A60D0(instance)" if c == "b" else A[c] for c in perm) + ")"))]
    for perm in itertools.permutations("itm"):
        inl = "static inline void GcnMatApply(" + ", ".join(P[c] for c in perm) + ") {\n" + arr + BODYDECL + REST + "}\n\n"
        fn = SIG + "\n    GcnMatApply(" + ", ".join(A[c] for c in perm) + ");\n    return instance;\n}\n"
        REPL["in%d_%s" % (rev, "".join(perm))] = [(OLD, inl + fn)]
