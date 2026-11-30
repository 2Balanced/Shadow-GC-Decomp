"""Wave 44 (w5): fn_8049572C, 32-bit case: no row pointer in the source; the pixel address is
src + srcRow + x * 4 (the compiler hoists src + srcRow and derives the x * 4 counter)."""
import os
exec(open(os.path.join(os.path.dirname(__file__), "RenderWare_RwGameCubeRaster_W44e.py")).read().split("REST = ")[0])
def new(decl, init, use):
    return decl + """        tilesPerRow = ((width + 3) & ~3) >> 2;
        for (y = 0, srcRow = 0; y < height; y++) {
""" + init + """            tileOffset = 0;
            for (x = 0; x < width; x++) {
                if ((x & 3) == 0) tileOffset = (rowBase + (x >> 2)) << 4;
                at = (tileOffset << 2) + ((lineOffset + (x & 3)) << 1);
""" + use + "            }\n"
T = "        RwInt32 tilesPerRow;\n        RwInt32 y;\n"
R = "        RwInt32 rowBase;\n        RwInt32 lineOffset;\n        RwInt32 x;\n        RwInt32 tileOffset;\n        RwInt32 at;\n"
DEC = {"sf": "        RwInt32 srcRow;\n        u16 *from;\n" + T + R, "fs": "        u16 *from;\n        RwInt32 srcRow;\n" + T + R,
       "s_f": "        RwInt32 srcRow;\n" + T + "        u16 *from;\n" + R, "s": "        RwInt32 srcRow;\n" + T + R}
I = {"rl": "            rowBase = tilesPerRow * (y >> 2);\n            lineOffset = (y & 3) << 2;\n", "lr": "            lineOffset = (y & 3) << 2;\n            rowBase = tilesPerRow * (y >> 2);\n"}
U = {"a": "                from = (u16 *)(src + srcRow + x * 4);\n                *(u16 *)(dst + at) = from[0];\n                *(u16 *)(dst + (at + 0x20)) = from[1];\n",
     "b": "                from = (u16 *)(src + (srcRow + x * 4));\n                *(u16 *)(dst + at) = from[0];\n                *(u16 *)(dst + (at + 0x20)) = from[1];\n",
     "c": "                from = (u16 *)((src + srcRow) + (x << 2));\n                *(u16 *)(dst + at) = from[0];\n                *(u16 *)(dst + (at + 0x20)) = from[1];\n",
     "d": "                *(u16 *)(dst + at) = *(u16 *)(src + srcRow + x * 4);\n                *(u16 *)(dst + (at + 0x20)) = *(u16 *)(src + srcRow + x * 4 + 2);\n",
     "e": "                from = &((u16 *)(src + srcRow))[x * 2];\n                *(u16 *)(dst + at) = from[0];\n                *(u16 *)(dst + (at + 0x20)) = from[1];\n"}
REPL = {}
for dk, dv in DEC.items():
    for ik, iv in I.items():
        for uk, uv in U.items():
            if (uk == "d") != (dk == "s"):
                continue
            REPL["%s_%s_%s" % (dk, ik, uk)] = [(OLD, new(dv, iv, uv))]
