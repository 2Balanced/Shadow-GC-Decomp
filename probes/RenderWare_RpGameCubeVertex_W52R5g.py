"""Wave 52 (R5): fn_80465ED4 - the weld map test as an inline (offset numbered after the size)."""
SCORE = ["fn_80465ED4"]
H = "static inline u32 *rwAlloc(u32 size) {"
T = "            if (((s32 *)descriptors[i * 2])[j] == -1) {\n"
HS = {
 "isfree": ("static inline s32 rwUnwelded(const u32 *descriptors, u32 i, u32 j) {\n    return ((s32 *)descriptors[i * 2])[j] == -1;\n}\n\n", "            if (rwUnwelded(descriptors, i, j)) {\n"),
 "mapat": ("static inline s32 rwMapAt(const u32 *descriptors, u32 i, u32 j) {\n    return ((s32 *)descriptors[i * 2])[j];\n}\n\n", "            if (rwMapAt(descriptors, i, j) == -1) {\n"),
 "mapptr": ("static inline s32 *rwMap(const u32 *descriptors, u32 i) {\n    return (s32 *)descriptors[i * 2];\n}\n\n", "            if (rwMap(descriptors, i)[j] == -1) {\n"),
 "mapj": ("static inline s32 rwMapJ(const s32 *map, u32 j) {\n    return map[j];\n}\n\n", "            if (rwMapJ((s32 *)descriptors[i * 2], j) == -1) {\n"),
 "mapjw": ("static inline s32 rwMapJw(const s32 *map, u32 j) {\n    j = j;\n    return map[j];\n}\n\n", "            if (rwMapJw((s32 *)descriptors[i * 2], j) == -1) {\n"),
}
REPL = {k: [(H, h + H), (T, t)] for k, (h, t) in HS.items()}
