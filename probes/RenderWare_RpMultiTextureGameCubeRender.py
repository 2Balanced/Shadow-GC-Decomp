# Wave 42 tables, built from the unit's source as it stood when each round ran; once a winning
# shape was adopted the anchors of the earlier rounds may be gone, and those variants then
# compile the current source unchanged.
# fn_804A6A08 (render callback of a multi-texture material).
SYMBOLS = {"fn_804A6A08": "void fn_804A6A08(RwGameCubeDisplayList *list, RpMaterial *material, void *a, void *b, void *object) {"}
_src = open(__file__.replace("probes", "src").replace("RenderWare_RpMultiTextureGameCubeRender.py", "RenderWare/RpMultiTextureGameCubeRender.c"), encoding="utf-8").read().replace("\r\n", "\n")
def _body(sym):
    a = _src.index(SYMBOLS[sym])
    i = _src.index("{", a + len(SYMBOLS[sym]) - 1)
    d = 0
    for k in range(i, len(_src)):
        if _src[k] == "{": d += 1
        elif _src[k] == "}":
            d -= 1
            if d == 0: return _src[i + 1:k]
_B = _body("fn_804A6A08")
XTRA = {"fn_804A6A08": r"""
static inline void GcnMatUndoA(GcnMatInstanceBody *body) {
    s32 j;
    for (j = 0; j < body->numTexGens; j++) {
        if (body->texGens[j].flags & 4) {
            GXSetTexCoordScaleManually(j, 0, 0, 0);
        }
    }
    if (body->numIndStages != 0) {
        GXSetNumIndStages(0);
        for (j = 0; j < body->numIndStages; j++) {
            GXSetIndTexCoordScale(j, 0, 0);
        }
        for (j = 0; j < body->numTevStages; j++) {
            if (body->tevStages[j].indirect != 0) {
                GXSetTevDirect(j);
            }
        }
    }
}
"""}
# "undoA" (the restore loops as a helper of their own) is the shape the source now has.
BODIES = {"fn_804A6A08": {}}
if "        body = (GcnMatInstanceBody *)fn_804A60D0(data->effect);\n" in _B:
    _old = _B[_B.index("        body = (GcnMatInstanceBody *)fn_804A60D0(data->effect);\n"):_B.index("    } else {\n        fn_80399000(list->data, list->size);")]
    BODIES["fn_804A6A08"]["undoA"] = _B.replace(_old, "        GcnMatUndoA((GcnMatInstanceBody *)fn_804A60D0(data->effect));\n").replace("        GcnMatInstanceBody *body;\n        s32 j;\n", "")
    BODIES["fn_804A6A08"]["undoA_body"] = _B.replace(_old, "        body = (GcnMatInstanceBody *)fn_804A60D0(data->effect);\n        GcnMatUndoA(body);\n").replace("        s32 j;\n", "")

SYMBOLS["fn_804A6170"] = "RwMatrix *fn_804A6170(s32 type, RwMatrix *matrix, RwMatrix *out) {"
_B2 = _body("fn_804A6170")
XTRA["fn_804A6170"] = "static inline RwMatrix *GcnMatIdentity(void) {\n    return &lbl_805E31CC;\n}\n\n"
BODIES["fn_804A6170"] = {
    "idFn": _B2.replace("        return &lbl_805E31CC;\n", "        return GcnMatIdentity();\n"),
    "idLocal": _B2.replace("        return &lbl_805E31CC;\n", "        {\n            RwMatrix *identity = &lbl_805E31CC;\n            return identity;\n        }\n"),
    "idFnBoth": _B2.replace("        return &lbl_805E31CC;\n", "        return GcnMatIdentity();\n").replace("fn_8047EBB8(out, matrix, &lbl_805E31CC);", "fn_8047EBB8(out, matrix, GcnMatIdentity());"),
}

XTRA["fn_804A6170"] += r"""static inline RwMatrix *GcnMatTimesIdentity(RwMatrix *matrix, RwMatrix *out) {
    if (matrix != NULL) {
        fn_8047EBB8(out, matrix, &lbl_805E31CC);
        return out;
    }
    return &lbl_805E31CC;
}

static inline RwMatrix *GcnMatOrNull(RwMatrix *matrix) {
    if (matrix != NULL) return matrix;
    return NULL;
}

"""
_t3 = """    if (type == 3) {
        if (matrix != NULL) {
            fn_8047EBB8(out, matrix, &lbl_805E31CC);
            return out;
        }
        return &lbl_805E31CC;
    }
"""
if not (_t3 in _B2):
    pass
BODIES["fn_804A6170"]["t3fn"] = _B2.replace(_t3, "    if (type == 3) {\n        return GcnMatTimesIdentity(matrix, out);\n    }\n")
BODIES["fn_804A6170"]["t3var"] = _B2.replace(_t3, """    if (type == 3) {
        RwMatrix *result;
        if (matrix != NULL) {
            fn_8047EBB8(out, matrix, &lbl_805E31CC);
            result = out;
        } else {
            result = &lbl_805E31CC;
        }
        return result;
    }
""")
BODIES["fn_804A6170"]["t3cond"] = _B2.replace(_t3, """    if (type == 3) {
        return (matrix != NULL) ? (fn_8047EBB8(out, matrix, &lbl_805E31CC), out) : &lbl_805E31CC;
    }
""")
