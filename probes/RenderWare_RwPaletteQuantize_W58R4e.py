# Wave 58 R4: fn_8048FAB0 (92 rows): retail reloads the width every row (ours hoists it), counts
# rows/columns unsigned (cmplwi), masks the high nibble ((x << 4) & 0xF0) and steps the 32-bit
# source before the lookup's call.
import itertools as _it
SCORE = ["fn_8048FAB0"]
NC = [("                 const RwImage *img) {", "                 RwImage *img) {")]
U = [("    s32 height;\n    s32 width;\n\n    if (dstDepth == 4", "    u32 height;\n    u32 width;\n\n    if (dstDepth == 4")]
M = [("                        *dst |= index << 4;\n", "                        *dst |= (index & 0xF) << 4;\n")] * 2
_C4_OLD = """                    s32 shift = 8 - palQuantDepth;
                    u8 index = fn_8048F4B4(pq->root, PALQUANTADDRESS(color, shift), palQuantDepth);

                    color++;
"""
_C4_A = """                    s32 shift = 8 - palQuantDepth;
                    u32 address = PALQUANTADDRESS(color, shift);
                    u8 index;

                    color++;
                    index = fn_8048F4B4(pq->root, address, palQuantDepth);
"""
_C8_OLD = """                    s32 shift = 8 - palQuantDepth;

                    *dst++ = fn_8048F4B4(pq->root, PALQUANTADDRESS(color, shift), palQuantDepth);
                    color++;
"""
_C8_A = """                    s32 shift = 8 - palQuantDepth;
                    u32 address = PALQUANTADDRESS(color, shift);

                    color++;
                    *dst++ = fn_8048F4B4(pq->root, address, palQuantDepth);
"""
CA = [(_C4_OLD, _C4_A), (_C8_OLD, _C8_A)]
REPL = {}
for flags in _it.product((0, 1), repeat=4):
    name = "v_" + "".join(c for c, f in zip("numc", flags) if f) if any(flags) else "cur"
    REPL[name] = (NC if flags[0] else []) + (U if flags[1] else []) + (M if flags[2] else []) + (CA if flags[3] else [])
