"""Wave 44 (w5): fn_804A1A08 round 4 (after the addressing fix): where the base raster and the
height image are declared among the other saved locals; texture and raster ahead or behind."""
SCORE = ["fn_804A1A08"]
OLD = """    RwImage *heightImage;
    RwRaster *heightRaster = heightTexture->raster;
    s32 heightWidth = heightRaster->width;
    s32 heightHeight = heightRaster->height;
    s32 width;
    s32 height;
    RwTexture *texture;
    RwRaster *baseRaster = NULL;
    RwImage *image;
    RwRaster *raster;
"""
# keys: R height raster, B base raster, X/Y height width/height, w/h width/height, G height image,
# i image, t texture, q raster (no two keys differ only by case: variant names become directories)
D = {"R": "    RwRaster *heightRaster = heightTexture->raster;\n", "B": "    RwRaster *baseRaster = NULL;\n",
     "X": "    s32 heightWidth = heightRaster->width;\n", "Y": "    s32 heightHeight = heightRaster->height;\n",
     "w": "    s32 width;\n", "h": "    s32 height;\n", "G": "    RwImage *heightImage;\n", "i": "    RwImage *image;\n",
     "t": "    RwTexture *texture;\n", "q": "    RwRaster *raster;\n"}
REPL = {}
base = list("RXYwhi")
for bp in range(7):
    o1 = base[:bp] + ["B"] + base[bp:]
    for ip in range(8):
        o = o1[:ip] + ["G"] + o1[ip:]
        for tail in ("tq", "qt"):
            REPL["".join(o) + "_" + tail] = [(OLD, "".join(D[c] for c in o + list(tail)))]
        REPL["tq_" + "".join(o)] = [(OLD, "".join(D[c] for c in ["t", "q"] + o))]
