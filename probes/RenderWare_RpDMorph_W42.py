"""Wave 42, RenderWare/RpDMorph.c: fn_80443A74 (the delta-applying render callback): declaration
order of the delta array pointers and the target counter."""
import itertools
SCORE = ["fn_80443A74"]
NL = chr(10)
I = "    "
M = {"V": "R1V3d *deltaVertices;", "N": "R1V3d *deltaNormals;", "P": "u8 *deltaPreLitLum;", "U": "float *deltaTexCoords;", "i": "u32 i;"}
CUR = "".join(I + M[c] + NL for c in "VNPUi")
REPL = {"base": []}
for p in ["NPUiV", "NPUVi", "iNPUV", "VNPUi", "NPiUV", "UPNiV", "NPUi" + "V"]:
    REPL[p] = [(CUR, "".join(I + M[c] + NL for c in p))]
for p in itertools.permutations("NPUi"):
    o = "".join(p) + "V"
    REPL.setdefault(o, [(CUR, "".join(I + M[c] + NL for c in o))])
