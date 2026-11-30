"""Wave 43: the prelight alpha flag as an inline function (retail reaches the header through a copy
of its own, r21, inside the vertex loop: an inline function's parameter)."""
import os

SCORE = ["fn_8046C0D4", "fn_8046B79C"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpGeometryGameCubeInstance.c"),
            encoding="utf-8").read()
_a = _src.index("#define SET_ALPHA_FLAG(header, geom)")
_b = _src.index("    }\n", _src.index("(header)->flags &= ~1;                                                       \\\n        }", _a)) + 6
MAC = _src[_a:_b]
BS = chr(92)

FN1 = """static void SetAlphaFlag(RwGameCubeInstHeader *header, RpGeometry *geom) {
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
"""
FN2 = FN1.replace("""            for (v = 0; v < geom->numVertices; v++) {
                if (geom->preLitLum[v].alpha < 0xFF) {
                    header->flags |= 1;
                    break;
                }
            }""", """            SetAlphaFromColours(header, geom);""")
HELP = """static void SetAlphaFromColours(RwGameCubeInstHeader *header, RpGeometry *geom) {
    s32 v;

    for (v = 0; v < geom->numVertices; v++) {
        if (geom->preLitLum[v].alpha < 0xFF) {
            header->flags |= 1;
            break;
        }
    }
}
"""
FN2 = FN2.replace("            s32 v;\n            header->flags &= ~1;\n            SetAlphaFromColours", "            header->flags &= ~1;\n            SetAlphaFromColours")
REPL = {"cur": [], "fn": [(MAC, FN1)], "loopfn": [(MAC, HELP + FN2)],
        "loopfn_only": [(MAC, HELP + MAC.replace(
            "            for (v = 0; v < (geom)->numVertices; v++) {                                  " + BS + "\n"
            "                if ((geom)->preLitLum[v].alpha < 0xFF) {                                 " + BS + "\n"
            "                    (header)->flags |= 1;                                                " + BS + "\n"
            "                    break;                                                               " + BS + "\n"
            "                }                                                                        " + BS + "\n"
            "            }                                                                            " + BS + "\n",
            "            SetAlphaFromColours((header), (geom));                                       " + BS + "\n"))]}
