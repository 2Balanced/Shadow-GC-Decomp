"""Wave 52 (R5): fn_80465CDC - inline parameter order and a per-index inline (index u32, narrowed at its uses)."""
import itertools
SCORE = ["fn_80465CDC"]
SIG = "static inline void RenumberIndices(u16 *dst, const u16 *src, const s32 *remap, u32 numIndices) {"
CALL = "        RenumberIndices(rows[i], indexLists[i], remaps[i].remap, numIndices);"
BODY = """        u32 index = *src;
        u32 below = 0;
        u16 k;
        if (remap[(u16)index] != -1) {
            index = (u16)remap[(u16)index];
        }
        for (k = 0; k < (u16)index; k++) {
            if (remap[k] != -1) {
                below++;
            }
        }
        src++;
        *dst = index - below;
        dst++;
"""
ONE = """static inline u16 RenumberIndex(const s32 *remap, u32 index) {
    u32 below = 0;
    u16 k;
    if (remap[(u16)index] != -1) {
        index = (u16)remap[(u16)index];
    }
    for (k = 0; k < (u16)index; k++) {
        if (remap[k] != -1) {
            below++;
        }
    }
    return index - below;
}

"""
ORDERS = {
 "dsr": ("u16 *dst, const u16 *src, const s32 *remap", "rows[i], indexLists[i], remaps[i].remap"),
 "rsd": ("const s32 *remap, const u16 *src, u16 *dst", "remaps[i].remap, indexLists[i], rows[i]"),
 "sdr": ("const u16 *src, u16 *dst, const s32 *remap", "indexLists[i], rows[i], remaps[i].remap"),
 "rds": ("const s32 *remap, u16 *dst, const u16 *src", "remaps[i].remap, rows[i], indexLists[i]"),
 "srd": ("const u16 *src, const s32 *remap, u16 *dst", "indexLists[i], remaps[i].remap, rows[i]"),
 "drs": ("u16 *dst, const s32 *remap, const u16 *src", "rows[i], remaps[i].remap, indexLists[i]"),
}
BODS = {
 "flat": BODY,
 "one": "        *dst = RenumberIndex(remap, *src);\n        src++;\n        dst++;\n",
 "onepp": "        *dst++ = RenumberIndex(remap, *src++);\n",
}
REPL = {}
for (ok, (sig, args)), (bk, body) in itertools.product(ORDERS.items(), BODS.items()):
    r = [(SIG, ("" if bk == "flat" else ONE) + SIG.replace("u16 *dst, const u16 *src, const s32 *remap", sig)),
         (CALL, CALL.replace("rows[i], indexLists[i], remaps[i].remap", args))]
    if bk != "flat":
        r.append((BODY, body))
    REPL[ok + "_" + bk] = r
