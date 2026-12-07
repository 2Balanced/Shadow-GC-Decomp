"""Wave 53 (R5): fn_8046E3E0 - counter types and the header spelling."""
import itertools
SCORE = ["fn_8046E3E0"]
D = "    u32 numStrips = 0;\n    u32 i;\n    u32 numVertices = 0;\n    u32 run = 0;\n"
W = "        u8 *head = out + numStrips * 3 + numVertices * vertexSize;  \\\n"
HW = {
 "cur": W,
 "b": "        u8 *head = out + (numStrips * 3 + numVertices * vertexSize); \\\n",
 "c": "        u8 *head = &out[numStrips * 3] + numVertices * vertexSize;  \\\n",
 "d": "        u8 *head = out + numStrips * 3 + vertexSize * numVertices;  \\\n",
 "e": "        u8 *head = out + 3 * numStrips + numVertices * vertexSize;  \\\n",
}
REPL = {}
for ts, tv, tr, hw in itertools.product(("u32", "s32"), ("u32", "s32"), ("u32", "s32"), HW):
    d = "    %s numStrips = 0;\n    u32 i;\n    %s numVertices = 0;\n    %s run = 0;\n" % (ts, tv, tr)
    REPL["%s%s%s_%s" % (ts, tv, tr, hw)] = [(D, d), (W, HW[hw])]
