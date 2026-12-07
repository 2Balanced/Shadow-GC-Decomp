"""Wave 55 (agent G3): fn_8043CA7C with the sample address split; the region's bytes 5, 6, 7 read
through the parameter or through the byte pointer r."""
import itertools
SCORE = ["fn_8043CA7C"]
SRC = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
NL = "\r\n" if "\r\n" in SRC else "\n"
OLD = "    sample = (u8 *)table + GCAX_REF_OFFSET(table->field_0x0) + *(u32 *)region * sizeof(GcaxSample);"
SPLIT = "    sample = (u8 *)table + GCAX_REF_OFFSET(table->field_0x0);" + NL + "    sample += *(u32 *)region * sizeof(GcaxSample);"
C5 = "    curve = first + r[5] * 0x80;"
V6 = ["    if (velocity < r[6]) {" + NL + "        velocity = r[6];", "    if (velocity > r[7]) {" + NL + "        velocity = r[7];"]
REPL = {}
P = {"r": "r", "g": "((u8 *)region)"}
for a, b, c in itertools.product("rg", repeat=3):
    rep = [(OLD, SPLIT), (C5, C5.replace("r[5]", P[a] + "[5]")), (V6[0], V6[0].replace("r[6]", P[b] + "[6]")), (V6[1], V6[1].replace("r[7]", P[c] + "[7]"))]
    REPL["s" + a + b + c] = rep
    REPL["w" + a + b + c] = rep[1:]
