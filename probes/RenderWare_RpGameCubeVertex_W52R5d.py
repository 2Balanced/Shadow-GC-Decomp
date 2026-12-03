"""Wave 52 (R5): fn_80465CDC - the index as the caller's local, reached through a pointer."""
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
PB = BODY.replace("        u32 index = *src;\n", "").replace("        u16 k;\n", "        u16 k;\n        index = *src;\n").replace("index", "*pi")
DECL = "    u32 i;\n\n    rowSize"
ORDERS = {
 "dsr": ("u16 *dst, const u16 *src, const s32 *remap", "rows[i], indexLists[i], remaps[i].remap"),
 "rsd": ("const s32 *remap, const u16 *src, u16 *dst", "remaps[i].remap, indexLists[i], rows[i]"),
 "rds": ("const s32 *remap, u16 *dst, const u16 *src", "remaps[i].remap, rows[i], indexLists[i]"),
 "sdr": ("const u16 *src, u16 *dst, const s32 *remap", "indexLists[i], rows[i], remaps[i].remap"),
 "srd": ("const u16 *src, const s32 *remap, u16 *dst", "indexLists[i], remaps[i].remap, rows[i]"),
 "drs": ("u16 *dst, const s32 *remap, const u16 *src", "rows[i], remaps[i].remap, indexLists[i]"),
}
REPL = {}
for (ok, (sig, args)), pos, dpos in itertools.product(ORDERS.items(), ("first", "last"), ("top", "bot")):
    s2 = sig + ", u32 numIndices, u32 *pi" if pos == "last" else "u32 *pi, " + sig + ", u32 numIndices"
    a2 = args + ", numIndices, &index" if pos == "last" else "&index, " + args + ", numIndices"
    d = DECL.replace("    u32 i;\n", "    u32 i;\n    u32 index;\n") if dpos == "bot" else DECL.replace("    u32 i;\n", "    u32 i;\n").replace("\n\n    rowSize", "\n\n    rowSize")
    r = [(SIG, "static inline void RenumberIndices(" + s2 + ") {"),
         (CALL, "        RenumberIndices(" + a2 + ");"), (BODY, PB)]
    if dpos == "bot":
        r.append((DECL, d))
    else:
        r.append(("    u32 rowSize;\n    u16 **rows;", "    u32 index;\n    u32 rowSize;\n    u16 **rows;"))
    REPL[ok + pos + dpos] = r
for k in list(REPL):
    r = [x for x in REPL[k] if x[0] not in (DECL, "    u32 rowSize;\n    u16 **rows;")]
    r = [(a, b.replace("&index", "&offset")) for a, b in r]
    REPL[k.replace("bot", "").replace("top", "") + "_off"] = r
