"""Wave 47 (r2, round 2): 32-bit case's row as an inline function (a copied zero gives the offset's
li a dependant, which would schedule it early)."""
SCORE = ["fn_8049572C"]
FN = "void fn_8049572C(u8 *dst"
LOOP = """            offset = 0;
            rowBase = tilesPerRow * (y >> 2);
            lineOffset = (y & 3) << 2;
            line = src + srcRow;
            tileOffset = 0;
            for (x = 0; x < width; x++) {
                if ((x & 3) == 0) tileOffset = (rowBase + (x >> 2)) << 4;
                at = (tileOffset << 2) + ((lineOffset + (x & 3)) << 1);
                from = (u16 *)(line + offset);
                *(u16 *)(dst + at) = from[0];
                *(u16 *)(dst + (at + 0x20)) = from[1];
                offset += 4;
            }
"""
BODY = """    for (x = 0; x < width; x++) {
        if ((x & 3) == 0) tileOffset = (rowBase + (x >> 2)) << 4;
        at = (tileOffset << 2) + ((lineOffset + (x & 3)) << 1);
        from = (u16 *)(line + offset);
        *(u16 *)(dst + at) = from[0];
        *(u16 *)(dst + (at + 0x20)) = from[1];
        offset += 4;
    }
"""
DECLS = ["    RwInt32 offset;\n", "    RwInt32 tileOffset;\n", "    RwInt32 x;\n", "    RwInt32 at;\n", "    u16 *from;\n"]
import itertools
REPL = {}
for n, perm in enumerate(itertools.permutations(range(5))):
    if n % 6: continue
    decl = "".join(DECLS[k] for k in perm)
    for ik, inits in (("i", "    offset = 0;\n    tileOffset = 0;\n"), ("j", "    tileOffset = 0;\n    offset = 0;\n")):
        helper = "static inline void TileRow32(u8 *dst, u8 *line, RwInt32 rowBase, RwInt32 lineOffset, RwInt32 width) {\n" + decl + inits + BODY + "}\n\n"
        call = "            rowBase = tilesPerRow * (y >> 2);\n            lineOffset = (y & 3) << 2;\n            line = src + srcRow;\n            TileRow32(dst, line, rowBase, lineOffset, width);\n"
        REPL["%s%s" % ("".join(map(str, perm)), ik)] = [(FN, helper + FN), (LOOP, call)]
