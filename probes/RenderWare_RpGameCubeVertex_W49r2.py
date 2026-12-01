"""Wave 49 (r2): fn_80465ED4: size (inline result, v57) must be coloured before the weld map's
strength-reduced offset (v50): the map walked by a pointer of its own instead."""
SCORE = ["fn_80465ED4"]
L = """        u32 j;
        u32 size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));
        u8 *source = *(u8 **)(inputs + i * 0x18);
        u8 *dest = (u8 *)result[i * 2];
        { for (j = 0; j < vertices; j++) {
            if (((s32 *)descriptors[i * 2])[j] == -1) {"""
REPL = {
 "p_last": [(L, """        u32 j;
        u32 size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));
        u8 *source = *(u8 **)(inputs + i * 0x18);
        u8 *dest = (u8 *)result[i * 2];
        s32 *map = (s32 *)descriptors[i * 2];
        { for (j = 0; j < vertices; j++) {
            if (*map++ == -1) {""")],
 "p_first": [(L, """        s32 *map = (s32 *)descriptors[i * 2];
        u32 j;
        u32 size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));
        u8 *source = *(u8 **)(inputs + i * 0x18);
        u8 *dest = (u8 *)result[i * 2];
        { for (j = 0; j < vertices; j++) {
            if (*map++ == -1) {""")],
 "p_idx": [(L, """        u32 j;
        u32 size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));
        u8 *source = *(u8 **)(inputs + i * 0x18);
        u8 *dest = (u8 *)result[i * 2];
        s32 *map = (s32 *)descriptors[i * 2];
        { for (j = 0; j < vertices; j++) {
            if (map[j] == -1) {""")],
 "jfirst": [(L, """        u32 j;
        u32 size;
        u8 *source = *(u8 **)(inputs + i * 0x18);
        u8 *dest = (u8 *)result[i * 2];
        size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));
        { for (j = 0; j < vertices; j++) {
            if (((s32 *)descriptors[i * 2])[j] == -1) {""")],
 "off": [(L, """        u32 j;
        u32 size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));
        u8 *source = *(u8 **)(inputs + i * 0x18);
        u8 *dest = (u8 *)result[i * 2];
        u32 off;
        { for (j = 0, off = 0; j < vertices; j++, off += 4) {
            if (*(s32 *)((u8 *)descriptors[i * 2] + off) == -1) {""")],
}
