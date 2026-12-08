# Wave 58 R4: fn_8048F1E4's depth-limited call. fn_8048DAC8 as an out-of-line wrapper around the
# static inline PalQuantLeafColour (an expansion numbers its locals in declaration order: the
# standalone then colours the channels as the expansions do).
import re as _re
SCORE = ["fn_8048DAC8", "fn_8048F1E4", "fn_8048F5D0"]
_s = open("src/RenderWare/RwPaletteQuantize.c", "rb").read().decode().replace("\r\n", "\n")
DAC = _re.search(r"/\* The colour a leaf stands for\. \*/\nvoid fn_8048DAC8\(RwRGBA \*color, rwPalQuantLeaf \*leaf\) \{\n.*?\n}\n\n", _s, _re.S).group(0)
PLC = _re.search(r"/\* The same colour as expanded.*?\*/\nstatic inline void PalQuantLeafColour\(RwRGBA \*color, rwPalQuantLeaf \*leaf\) \{\n.*?\n}\n\n", _s, _re.S).group(0)
WRAP = "/* The colour a leaf stands for. */\nvoid fn_8048DAC8(RwRGBA *color, rwPalQuantLeaf *leaf) {\n    PalQuantLeafColour(color, leaf);\n}\n\n"
CALL = ("            PalQuantLeafColour(&palette[index], &node->leaf);\n", "            fn_8048DAC8(&palette[index], &node->leaf);\n")
CALL2 = ("            PalQuantLeafColour(&palette[i], &pq->Mvol[i]);\n", "            fn_8048DAC8(&palette[i], &pq->Mvol[i]);\n")
W = [(DAC, ""), (PLC, PLC + WRAP)]
REPL = {"w1": W, "w2": W + [CALL], "w3": W + [CALL, ("#pragma inline_depth(2)\nint fn_8048F1E4", "#pragma inline_depth(3)\nint fn_8048F1E4")],
        "w4": W + [CALL, CALL2], "w5": W + [CALL, CALL2, ("#pragma inline_depth(2)\nint fn_8048F1E4", "#pragma inline_depth(3)\nint fn_8048F1E4")]}
_PLCDEF = "static inline void PalQuantLeafColour(RwRGBA *color, rwPalQuantLeaf *leaf) {"
_PLCEND = PLC[PLC.index(_PLCDEF):]
_AI = [(_PLCEND, "#pragma push\n#pragma always_inline on\n" + _PLCEND + "#pragma pop\n")]
REPL["x1"] = W + [CALL] + _AI
REPL["x2"] = W + [CALL, (WRAP, "#pragma push\n#pragma always_inline on\n" + WRAP + "#pragma pop\n")]
REPL["x4"] = W + [CALL, (_PLCDEF, "static void PalQuantLeafColour(RwRGBA *color, rwPalQuantLeaf *leaf) {")]
REPL["x5"] = W + [CALL, (WRAP, "#pragma push\n#pragma inline_depth(1)\n" + WRAP + "#pragma pop\n")]
REPL["x6"] = W + [CALL, ("#pragma inline_max_size(800)\n#pragma inline_depth(2)\nint fn_8048F1E4", "#pragma inline_max_size(800)\n#pragma inline_depth(2)\n#pragma always_inline on\nint fn_8048F1E4")]
# The wrapper costs one inline level inside fn_8048F1E4: depth 3/4 with a size limit that stops
# fn_8048F1E4's own third expansion.
import os as _os
if _os.environ.get("W58R4J") == "2":
    REPL = {}
    _P0 = "#pragma inline_max_size(800)\n#pragma inline_depth(2)\nint fn_8048F1E4"
    for _d in (3, 4):
        for _m in (50, 100, 150, 200, 250, 300, 350, 400, 450, 500, 600, 700, 800, 1000, 1500):
            REPL["d%d_m%d" % (_d, _m)] = W + [CALL, (_P0, "#pragma inline_max_size(%d)\n#pragma inline_depth(%d)\nint fn_8048F1E4" % (_m, _d))]
        for _t in (500, 1000, 1500, 2000, 3000, 4000, 6000, 8000):
            REPL["d%d_t%d" % (_d, _t)] = W + [CALL, (_P0, "#pragma inline_max_size(800)\n#pragma inline_max_total_size(%d)\n#pragma inline_depth(%d)\nint fn_8048F1E4" % (_t, _d))]
