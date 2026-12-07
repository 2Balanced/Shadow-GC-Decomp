"""Wave 57 (agent G4): EffectShimmerRW3::vf_0x10 (Draw): what consumes the unit's @N numbers
between Draw's int->float and u32->float conversion doubles (retail @877/@879: one name between,
ours @866/@870: three). Variants that move or drop conversions, read by the @N of .rodata."""
import os

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "EffectShimmerRW3.cpp")).read()
SW = "    float screenWidth = rect.w;\n"
SH = "    float screenHeight = rect.h;\n"
UV = "    float v[2] = {(0.5f + y) / height, (0.5f + (y + rect.h)) / height};\n"
REPL = {
    "base": [],
    "swlate": [(SW + SH, ""), (UV, UV + SW + SH)],
    "wfirst": [(SW + SH, SW), (UV, UV + SH)],
    "hfirst": [(SW + SH, SH), (UV, UV + SW)],
}

# Where the names go: drop case 1's body, or add one extra local CSE in case 0.
_d = _src.index("    case 1: {")
_e = _src.index("        if (ended) {", _d)
REPL["nocase1"] = [(_src[_d:_e], "    case 1: {\n        bool ended = true;\n")]
REPL["c0extra"] = [("                    float waveY = m_waveY[row + i];\n",
                    "                    float waveY = m_waveY[row + i] + m_waveY[row + i + 1];\n")]

# Conversion naming: one declaration, scalar u/v, width as float.
REPL["onedecl"] = [(SW + SH, "    float screenWidth = rect.w, screenHeight = rect.h;\n")]
REPL["intloc"] = [(SW + SH, "    s32 w = rect.w;\n    s32 h = rect.h;\n    float screenWidth = w;\n    float screenHeight = h;\n")]
