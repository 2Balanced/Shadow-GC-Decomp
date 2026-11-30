"""Wave 44 (w5): fn_80499C38: the declaration order of the inline set-up's raster, texture object
and extension (every inlined copy has the raster's and the extension's registers swapped), and the
operand order of the flags comparison."""
import itertools
SCORE = ["fn_80499C38"]
OLD = "                                    RwBool edgeLOD, RwInt32 maxAniso) {\n    RwDlRasterExt *ext;\n    GXTexObj *texObj;\n    RwDlRaster *raster;\n"
D = {"e": "    RwDlRasterExt *ext;\n", "t": "    GXTexObj *texObj;\n", "r": "    RwDlRaster *raster;\n"}
C = "(((RwDlTexExt *)texObj)->flags & 0xFFFF) != (texture->filterAddressing & 0xFFFF)"
C2 = "(texture->filterAddressing & 0xFFFF) != (((RwDlTexExt *)texObj)->flags & 0xFFFF)"
REPL = {}
for p in itertools.permutations("etr"):
    for c in (0, 1):
        if "".join(p) == "etr" and not c:
            continue
        REPL["".join(p) + "_%d" % c] = [(OLD, OLD.split("{\n")[0] + "{\n" + "".join(D[x] for x in p))] + ([(C, C2), (C, C2)] if c else [])
