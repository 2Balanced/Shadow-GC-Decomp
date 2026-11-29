r'''Wave 42: fn_8046C0D4 and fn_8046B79C: the alpha flag set as an inline function (its header
parameter would be the copy retail makes in r21).'''
SCORE = ["fn_8046C0D4", "fn_8046B79C"]
MACRO_OLD = r'''#define SET_ALPHA_FLAG(header, geom)                                                     \
    if ((geom)->flags & 8) {                                                             \
        RwGameCubeGeomFormat *format = RWGAMECUBEGEOMFORMAT(geom);                       \
        if (format == NULL) {                                                            \
            s32 v;                                                                       \
            (header)->flags &= ~1;                                                       \
            for (v = 0; v < (geom)->numVertices; v++) {                                  \
                if ((geom)->preLitLum[v].alpha < 0xFF) {                                 \
                    (header)->flags |= 1;                                                \
                    break;                                                               \
                }                                                                        \
            }                                                                            \
        } else if (format->clrType > 2) {                                                \
            (header)->flags |= 1;                                                        \
        } else {                                                                         \
            (header)->flags &= ~1;                                                       \
        }                                                                                \
    }
'''
FUNC = r'''/* Sets the instance's alpha flag from the geometry's prelight colours or its colour format. */
static void SetAlphaFlag(RwGameCubeInstHeader *header, RpGeometry *geom) {
    if (geom->flags & 8) {
        RwGameCubeGeomFormat *format = RWGAMECUBEGEOMFORMAT(geom);
        if (format == NULL) {
            s32 v;
            header->flags &= ~1;
            for (v = 0; v < geom->numVertices; v++) {
                if (geom->preLitLum[v].alpha < 0xFF) {
                    header->flags |= 1;
                    break;
                }
            }
        } else if (format->clrType > 2) {
            header->flags |= 1;
        } else {
            header->flags &= ~1;
        }
    }
}
#define SET_ALPHA_FLAG(header, geom) SetAlphaFlag((header), (geom))
'''
REPL = {
    "inline_fn": [(MACRO_OLD, FUNC.replace("static void SetAlphaFlag", "static inline void SetAlphaFlag"))],
    "static_fn": [(MACRO_OLD, FUNC)],
}
REPL["base"] = []
