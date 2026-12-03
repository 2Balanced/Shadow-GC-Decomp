"""Wave 51 (R3): RwPaletteQuantize's out-of-line extras: PalQuantLeafAddPixel (static, emitted),
PalQuantLeafColour (emitted for fn_8048F1E4's depth-limited call, retail calls fn_8048DAC8 there)
and fn_804900D4 (static inline, emitted at the end; retail has it global ahead of fn_804903F8)."""
SCORE = ["fn_8048DEB0", "fn_8048F1E4", "fn_804900D4", "fn_804903F8"]
AP = ("static void PalQuantLeafAddPixel(", "static inline void PalQuantLeafAddPixel(")
FR = ("static inline void fn_804900D4(", "void fn_804900D4(")
OLDF = """#pragma inline_depth(2)
int fn_8048F1E4(rwPalQuantNode *node, RwRGBA *palette, int index, int level) {
    if (node) {
        if (level > 0) {
            s32 i;

            for (i = 0; i < 16; i++) {
                index = fn_8048F1E4(node->child[i], palette, index, level - 1);
            }
"""
NEWF = """#pragma inline_depth(%d)
int fn_8048F1E4(rwPalQuantNode *node, RwRGBA *palette, int index, int level);
static inline int PalQuantLeafIndexWalk(rwPalQuantNode *node, RwRGBA *palette, int index, int level) {
    if (node) {
        if (level > 0) {
            s32 i;

            for (i = 0; i < 16; i++) {
                index = fn_8048F1E4(node->child[i], palette, index, level - 1);
            }
        } else {
            fn_8048DAC8(&palette[index], &node->leaf);
            node->leaf.index = index;
            index++;
        }
    }
    return index;
}

int fn_8048F1E4(rwPalQuantNode *node, RwRGBA *palette, int index, int level) {
    if (node) {
        if (level > 0) {
            s32 i;

            for (i = 0; i < 16; i++) {
                index = PalQuantLeafIndexWalk(node->child[i], palette, index, level - 1);
            }
"""
REPL = {"base": [], "ap": [AP], "fr": [FR], "apfr": [AP, FR]}
for d in (1, 2, 3):
    REPL["walk%d" % d] = [AP, FR, (OLDF, NEWF % d)]
