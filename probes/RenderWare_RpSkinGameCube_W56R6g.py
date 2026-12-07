"""Wave 56 (R6): fn_8044DE74 - the split-skin bone loads written out in the caller on its own
locals (declared at the top, RenderWare style) instead of two expansions of fn_8044DD1C (the greedy
colsim path wants the else branch's run counter, start and run count numbered just above the
parameters)."""
import os, itertools, random
SCORE = ["fn_8044DE74"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpSkinGameCube.c"),
            encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = _src.index("R2Atomic *fn_8044DE74(R2Atomic *atomic, R2GxNodeData *node) {")
b = _src.index("\n}\n", a) + 3
FN = _src[a:b]
CALL = """            if (skin->maxWeights == 1 && skin->split.numMeshes != 0) {
                fn_8044DD1C(skin, node->meshHeader->numMeshes - (remaining + 1),
                            (node->flags >> 4) & 1);
            }
"""
assert FN.count(CALL) == 2
BODY = """            if (skin->maxWeights == 1 && skin->split.numMeshes != 0) {
                u32 meshIndex = node->meshHeader->numMeshes - (remaining + 1);

                normals = (node->flags >> 4) & 1;
                counts = (const u8 *)skin->split.meshRLECount;
                start = (counts[meshIndex * 2] & 0x7F) * 2;
                numRuns = counts[meshIndex * 2 + 1];
                id = 0;
                for (k = 0; k < numRuns; k++) {
                    u8 b8 = ((u8 *)skin->split.meshRLE)[(u32)k * 2 + start];
                    count = ((u8 *)skin->split.meshRLE)[(u32)k * 2 + start + 1];
                    bone = b8;

                    for (j = 0; j < count; j++) {
                        fn_8044DC4C((R2Matrix *)lbl_8056D708.matrixCache + bone, id, normals);
                        id += 3;
                        bone++;
                    }
                }
            }
"""
DECL0 = "    R2Skin *skin;\n"
DL = {"b": "    u32 bone;\n", "c": "    u32 count;\n", "k": "    u8 k;\n", "s": "    u32 start;\n",
      "n": "    u32 numRuns;\n", "d": "    u32 id;\n", "j": "    u32 j;\n", "p": "    const u8 *counts;\n",
      "f": "    s32 normals;\n"}
FIRST0 = """        u32 i;
        u32 id;

        for (i = 0, id = 0;"""
FIRST1 = """        u32 i;

        for (i = 0, id = 0;"""
def V(order, shareid=True):
    f = FN.replace(CALL, BODY).replace(DECL0, DECL0 + "".join(DL[c] for c in order))
    if shareid:
        f = f.replace(FIRST0, FIRST1)
    return [(FN, f)]
REPL = {}
random.seed(1)
orders = ["bcksndjpf", "fpjdnskcb", "kndsjbcpf", "bcfksndjp", "cbfksndjp", "jdnskfbcp"]
for o in orders:
    REPL["s_" + o] = V(o)
    REPL["n_" + o] = V(o, False)
