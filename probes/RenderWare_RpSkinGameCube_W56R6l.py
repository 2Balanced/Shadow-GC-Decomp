"""Wave 56 (R6): fn_8044DE74 - the split-skin bone loads through a static inline twin of fn_8044DD1C
whose locals are written parameters or direct reads (fn_8044F9E4's lever: optimizer values are
numbered below the expansions' locals and their webs differ per expansion)."""
import os, itertools
SCORE = ["fn_8044DE74", "fn_8044DD1C"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpSkinGameCube.c"),
            encoding="utf-8", newline="").read().replace("\r\n", "\n")
ANCH = "/* Render callback: sets up the vertex format and the lighting, then draws the display list of\n"
assert ANCH in _src
CALL0 = "                fn_8044DD1C(skin, node->meshHeader->numMeshes - (remaining + 1),\n"
assert _src.count(CALL0) == 3
PR = "#pragma opt_strength_reduction off\n#pragma opt_propagation off\n"
PE = "#pragma opt_strength_reduction reset\n#pragma opt_propagation reset\n"
def helper(params, decls, body, pragmas=True):
    s = "static inline void SkinLoadMeshBones(%s) {\n%s\n%s}\n" % (params, decls, body)
    return (PR + s + PE + "\n") if pragmas else (s + "\n")
BODY0 = """    counts = (const u8 *)skin->split.meshRLECount;
    start = (counts[meshIndex * 2] & 0x7F) * 2;
    numRuns = counts[meshIndex * 2 + 1];
    id = 0;

    for (i = 0; i < numRuns; i++) {
        u8 b8 = ((u8 *)skin->split.meshRLE)[(u32)i * 2 + start];
        count = ((u8 *)skin->split.meshRLE)[(u32)i * 2 + start + 1];
        bone = b8;

        for (j = 0; j < count; j++) {
            fn_8044DC4C((R2Matrix *)lbl_8056D708.matrixCache + bone, id, normals);
            id += 3;
            bone++;
        }
    }
"""
DL = {"b": "    u32 bone;\n", "c": "    u32 count;\n", "i": "    u8 i;\n", "s": "    u32 start;\n",
      "n": "    u32 numRuns;\n", "d": "    u32 id;\n", "j": "    u32 j;\n", "p": "    const u8 *counts;\n"}
PT = {"b": "u32 bone", "c": "u32 count", "i": "u8 i", "s": "u32 start", "n": "u32 numRuns", "d": "u32 id",
      "j": "u32 j"}
def V(written, order="bcisndjp", pragmas=True, body=BODY0):
    params = "R2Skin *skin, u32 meshIndex, s32 normals" + "".join(", " + PT[c] for c in written)
    decls = "".join(DL[c] for c in order if c not in written)
    h = helper(params, decls, body, pragmas)
    call = "                SkinLoadMeshBones(skin, node->meshHeader->numMeshes - (remaining + 1),\n"
    rest = "                            (node->flags >> 4) & 1" + "".join(", 0" for c in written) + ");\n"
    old = CALL0 + "                            (node->flags >> 4) & 1);\n"
    assert old in _src
    return [(ANCH, h + ANCH), (old, call + rest), (old, call + rest)]
REPL = {"same": V(""), "same_np": V("", pragmas=False)}
for w in ["d", "i", "j", "s", "n", "b", "c", "ij", "dj", "di", "dij", "sn", "isn", "disn", "bc", "dijbc", "isnj"]:
    REPL["w_" + w] = V(w)
