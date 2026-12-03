"""Wave 50 (R2): fn_8047149C (METRICS1 reader). alloctrace (GC/1.3.2): retail has result r19,
texture r18, the new code list r22 and its size r24; ours gives the block locals newCodes/newCount
r18/r19 and result/texture r22/r24. Sweep: the two block locals moved to function level at every
position of the declaration list, in both orders."""
import os

SCORE = ["fn_8047149C"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "Rt2dFont.c"),
            encoding="utf-8").read()
_a = _src.index("Rt2dFont *fn_8047149C(Rt2dFont *font, RwChar *buffer, void *file, RwChar *line) {")
FN = _src[_a:_src.index("\n}\n", _a) + 3]

B0 = ("                        s32 newCount = lbl_805E1950.numGlyphCodes + 32;\n"
      "                        s32 *newCodes = (s32 *)RwMalloc(newCount * sizeof(s32), 0x30190);\n"
      "                        s32 k;\n")
B1 = ("                        s32 k;\n\n"
      "                        newCount = lbl_805E1950.numGlyphCodes + 32;\n"
      "                        newCodes = (s32 *)RwMalloc(newCount * sizeof(s32), 0x30190);\n")
DECL = FN[FN.index("{\n") + 2:FN.index("\n\n    current =")].split("\n")
REPL = {"cur": []}
for pos in range(len(DECL) + 1):
    for order in ("ab", "ba"):
        a = "    s32 newCount;" ; b = "    s32 *newCodes;"
        ins = [a, b] if order == "ab" else [b, a]
        d = DECL[:pos] + ins + DECL[pos:]
        fn = FN.replace("\n".join(DECL), "\n".join(d), 1).replace(B0, B1, 1)
        REPL["p%02d_%s" % (pos, order)] = [(FN, fn)]

# Retail's colours are ours with texture<->newCount and result<->newCodes swapped in the colouring
# order: the code list's pair is declared where texture and result are, and those two go last.
def swap(tail, rt="result_texture"):
    d = []
    for x in DECL:
        if x == "    RwTexture *texture;":
            d.append("    s32 newCount;")
        elif x == "    Rt2dFont *result;":
            d.append("    s32 *newCodes;")
        else:
            d.append(x)
    t = ["    Rt2dFont *result;", "    RwTexture *texture;"]
    if rt == "texture_result":
        t = t[::-1]
    d = d[:len(d) - tail] + t + d[len(d) - tail:] if tail else d + t
    return [(FN, FN.replace("\n".join(DECL), "\n".join(d), 1).replace(B0, B1, 1))]

for tail in range(0, 8):
    REPL["swap_t%d" % tail] = swap(tail)
    REPL["swapr_t%d" % tail] = swap(tail, "texture_result")
