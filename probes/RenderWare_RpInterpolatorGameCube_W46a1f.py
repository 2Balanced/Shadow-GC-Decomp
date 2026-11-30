"""Wave 46 (a1): fn_80464814 type spellings (gqr register or not, getter types, SetGQR6 param)."""
ALTS = {
 "g": ("    register u32 gqr;\n", ["    u32 gqr;\n"]),
 "set": ("static inline void SetGQR6(register u32 value) {", ["static inline void SetGQR6(u32 value) {"]),
 "nt": ("static inline u8 NormalType(u32 i) {", ["static inline u32 NormalType(u32 i) {", "static inline u8 NormalType(u8 i) {", "static inline u32 NormalType(u8 i) {"]),
 "nz": ("static inline u8 NormalSize(u32 i) {", ["static inline u32 NormalSize(u32 i) {", "static inline u8 NormalSize(u8 i) {"]),
 "nc": ("static inline u8 NormalScale(u32 i) {", ["static inline u32 NormalScale(u32 i) {", "static inline u8 NormalScale(u8 i) {"]),
 "sb": ("            u32 scaleBits = ", ["            u8 scaleBits = ", "            s32 scaleBits = "]),
}
