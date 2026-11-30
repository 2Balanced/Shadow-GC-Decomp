"""Wave 44 (w5): fn_804A1A08 round 3: the filter read ahead of the addressing, or from a local copy
of the texture's word (retail keeps the word in r4 and masks the filter between compare and branch)."""
import os
exec(open(os.path.join(os.path.dirname(__file__), "RenderWare_RpMatFX_W44.py")).read().split("INL = {")[0])
S1 = "    texture->filterAddressing = (texture->filterAddressing & 0xFFFF00FF) | (((addressing << 8) & 0xF00) | ((addressing << 12) & 0xF000));\n"
IT = """static inline s32 MatFXTexAddressing(const RwTexture *texture) {
    s32 result = 0;

    if (((texture->filterAddressing >> 8) & 0xF) == ((texture->filterAddressing >> 12) & 0xF)) result = (texture->filterAddressing >> 12) & 0xF;
    return result;
}

"""
IW = """static inline s32 MatFXAddressing(u32 word) {
    s32 result = 0;

    if (((word >> 8) & 0xF) == ((word >> 12) & 0xF)) result = (word >> 12) & 0xF;
    return result;
}

"""
def sel(a, b):
    return "    if (baseTexture != NULL) {\n" + a.replace("TEX", "baseTexture") + "    } else {\n" + (b or a).replace("TEX", "heightTexture") + "    }\n"
F = "        filter = TEX->filterAddressing & 0xFF;\n"
REPL = {
    "filt_first": [(OLDSEL, sel(F + "        addressing = MatFXTexAddressing(TEX);\n", None)), (SIG, IT + SIG), (OLDSET, S1)],
    "word_a": [(OLDSEL, sel("        u32 word = TEX->filterAddressing;\n        addressing = MatFXAddressing(word);\n        filter = word & 0xFF;\n", None)), (SIG, IW + SIG), (OLDSET, S1)],
    "word_b": [(OLDSEL, sel("        u32 word = TEX->filterAddressing;\n        filter = word & 0xFF;\n        addressing = MatFXAddressing(word);\n", None)), (SIG, IW + SIG), (OLDSET, S1)],
    "word_c": [(OLDSEL, sel("        addressing = MatFXAddressing(TEX->filterAddressing);\n" + F, None)), (SIG, IW + SIG), (OLDSET, S1)],
    "word_d": [(OLDSEL, sel(F + "        addressing = MatFXAddressing(TEX->filterAddressing);\n", None)), (SIG, IW + SIG), (OLDSET, S1)],
    "tern_ff": [(OLDSEL, sel(F + "        addressing = (((TEX->filterAddressing >> 8) & 0xF) == ((TEX->filterAddressing >> 12) & 0xF)) ? ((TEX->filterAddressing >> 12) & 0xF) : 0;\n", None)), (OLDSET, S1)],
    "if_ff": [(OLDSEL, sel(F + "        addressing = 0;\n        if (((TEX->filterAddressing >> 8) & 0xF) == ((TEX->filterAddressing >> 12) & 0xF)) addressing = (TEX->filterAddressing >> 12) & 0xF;\n", None)), (OLDSET, S1)],
    "if_af": [(OLDSEL, sel("        addressing = 0;\n        if (((TEX->filterAddressing >> 8) & 0xF) == ((TEX->filterAddressing >> 12) & 0xF)) addressing = (TEX->filterAddressing >> 12) & 0xF;\n" + F, None)), (OLDSET, S1)],
}
