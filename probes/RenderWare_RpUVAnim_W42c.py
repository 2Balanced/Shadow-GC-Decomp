"""Wave 42, RenderWare/RpUVAnim: fn_80453E24 (material stream write) as plain loops."""
SYMBOLS = {"fn_80453E24": "void *fn_80453E24(void *stream, u32 length, u8 *object)\n{"}
V1 = """    u32 *slots = (u32 *)(object + uvAnimMaterialOffset);
    u32 mask = 0;
    u32 size = 4;
    u32 i;

    for (i = 0; i < 8; i++) {
        if (slots[2 + i] != 0) {
            mask |= 1 << i;
            size += 0x20;
        }
    }
    if (fn_8047CEF0(stream, 1, size, 0x37002, 0x37) == 0) {
        return 0;
    }
    if (fn_8047D458(stream, &mask, 4) == 0) {
        return 0;
    }
    for (i = 0; i < 8; i++) {
        if (slots[2 + i] != 0) {
            fn_80480ED0(stream, (void *)fn_804548E4((u32 *)*(u32 *)slots[2 + i]), 0x20);
        }
    }
    return stream;
"""
BODIES = {"fn_80453E24": {"v1": V1}}
B = BODIES["fn_80453E24"]
B["v2"] = V1.replace("""            fn_80480ED0(stream, (void *)fn_804548E4((u32 *)*(u32 *)slots[2 + i]), 0x20);""", """            u32 *name = (u32 *)fn_804548E4((u32 *)*(u32 *)slots[2 + i]);
            fn_80480ED0(stream, name, 0x20);""")
B["v3"] = V1.replace("""    u32 mask = 0;
    u32 size = 4;
    u32 i;
""", """    u32 i;
    u32 mask = 0;
    u32 size = 4;
""")
