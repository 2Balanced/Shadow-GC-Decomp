"""Wave 53 (R2): fn_8044DD1C's declaration order, scored on itself and on its two expansions in
fn_8044DE74."""
import os
SCORE = ["fn_8044DE74", "fn_8044DD1C"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpSkinGameCube.c"),
            encoding="utf-8", newline="").read().replace("\r\n", "\n")
D0 = """    u32 bone;
    u32 count;
    u8 i;
    u32 start;
    u32 numRuns;
    u32 id;
    u32 j;
    const u8 *counts;
"""
assert D0 in _src
DL = {"b": "    u32 bone;\n", "c": "    u32 count;\n", "i": "    u8 i;\n", "s": "    u32 start;\n", "n": "    u32 numRuns;\n",
      "d": "    u32 id;\n", "j": "    u32 j;\n", "p": "    const u8 *counts;\n"}
REPL = {"cur": []}
for o in ("isndjcbp", "pisndjcb", "jdnsicbp", "bcisndjp", "cbisndjp", "isndjbcp"):
    REPL["o_" + o] = [(D0, "".join(DL[c] for c in o))]
