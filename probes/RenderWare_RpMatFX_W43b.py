"""Wave 43 (w5): fn_804A1A08 (bump texture): declaration orders with scoped pragmas."""
import itertools
SCORE = ["fn_804A1A08"]
SIG = "RwTexture *fn_804A1A08(RwTexture *baseTexture, RwTexture *heightTexture) {"
OLD = """RwTexture *fn_804A1A08(RwTexture *baseTexture, RwTexture *heightTexture) {
    RwRaster *heightRaster = heightTexture->raster;
    RwRaster *baseRaster = NULL;
    s32 heightWidth = heightRaster->width;
    s32 heightHeight = heightRaster->height;
    s32 width;
    s32 height;
    RwImage *heightImage;
    RwImage *image;
"""
D = {"R": "    RwRaster *heightRaster = heightTexture->raster;\n", "B": "    RwRaster *baseRaster = NULL;\n",
     "W": "    s32 heightWidth = heightRaster->width;\n", "H": "    s32 heightHeight = heightRaster->height;\n",
     "w": "    s32 width;\n", "h": "    s32 height;\n", "I": "    RwImage *heightImage;\n", "i": "    RwImage *image;\n"}
ENDS = "    fn_8048CE54(texture, name);\n    }\n    return texture;\n}\n"
orders = ["RBWHwhIi", "BRWHwhIi", "RBWHwhiI", "IiRBWHwh", "RBIiWHwh", "BRWHwhiI", "RIBWHwhi", "RBWHIiwh"]
REPL = {}
for o in orders:
    # keep initialisers that depend on earlier ones valid: W/H need R before them
    if o.index("R") > o.index("W") or o.index("R") > o.index("H"):
        continue
    body = SIG + "\n" + "".join(D[c] for c in o)
    for pr in ("", "opt_lifetimes", "opt_common_subs"):
        pairs = [(OLD, body)]
        if pr:
            pairs[0] = (OLD, "#pragma %s off\n" % pr + body)
            pairs.append((ENDS, ENDS + "#pragma %s reset\n" % pr))
        REPL[o + ("_" + pr if pr else "")] = pairs
