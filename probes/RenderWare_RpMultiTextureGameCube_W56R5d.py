"""Wave 56 (R5): fn_804A6F8C - the list lookups' v1/v2 wide (u32), so their loads go straight into
the variables and leave no coalesced copies (51 of the list's neighbours were such copies)."""
SCORE = ["fn_804A6F8C"]
src = open("src/RenderWare/RpMultiTextureGameCube.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
L8 = "    u32 v0 = INDEX(i);\n    u8 v2;\n    u8 v1;\n"
L16 = "    u32 v0 = INDEX(i);\n    u16 v2;\n    u16 v1;\n"
assert src.count(L8) == 1 and src.count(L16) == 1
W = "    u32 v0 = INDEX(i);\n    u32 v2;\n    u32 v1;\n"
W2 = "    u32 v0 = INDEX(i);\n    u32 v1;\n    u32 v2;\n"
REPL = {
    "wide": [(L8, W), (L16, W)],
    "wide2": [(L8, W2), (L16, W2)],
    "wide8": [(L8, W)],
    "wide16": [(L16, W)],
}
