"""Wave 42, RenderWare/RpUVAnim: fn_80453C04 (material copy) rewritten with an ok flag."""
SYMBOLS = {"fn_80453C04": "u32 *fn_80453C04(u32 *dest, u32 *source)\n{"}
V1 = """    u32 *destData = (u32 *)((u8 *)dest + uvAnimMaterialOffset);
    u32 *sourceData = (u32 *)((u8 *)source + uvAnimMaterialOffset);
    s32 ok = 1;
    u32 slot;

    for (slot = 0; slot < 8; slot++) {
        u32 *node = (u32 *)sourceData[2 + slot];
        if (node != NULL) {
            u32 *anim = (u32 *)*node;
            destData[2 + slot] = fn_804779DC(fn_804779A8(anim), *(u32 *)(*anim + 4));
            if (destData[2 + slot] == 0) {
                ok = 0;
                break;
            }
            fn_80477BF0((u32 *)destData[2 + slot], node);
            fn_80454618(anim);
        } else {
            destData[2 + slot] = 0;
        }
    }
    if (!ok) {
        u32 i;
        for (i = 0; i < slot; i++) {
            if (destData[2 + i] != 0) {
                fn_8045459C((u32 *)*(u32 *)destData[2 + i]);
                fn_80477A8C(destData[2 + i]);
            }
        }
        return NULL;
    }
    return dest;
"""
BODIES = {"fn_80453C04": {"v1": V1}}
B = BODIES["fn_80453C04"]
B["v2"] = V1.replace("""    u32 *destData = (u32 *)((u8 *)dest + uvAnimMaterialOffset);
    u32 *sourceData = (u32 *)((u8 *)source + uvAnimMaterialOffset);
    s32 ok = 1;
    u32 slot;
""", """    u32 *sourceData = (u32 *)((u8 *)source + uvAnimMaterialOffset);
    u32 *destData = (u32 *)((u8 *)dest + uvAnimMaterialOffset);
    s32 ok = 1;
    u32 slot;
""")
B["v3"] = V1.replace("""    s32 ok = 1;
    u32 slot;
""", """    u32 slot;
    s32 ok = 1;
""")
B["v4"] = V1.replace("""            u32 *anim = (u32 *)*node;
""", """            u32 *anim;

            anim = (u32 *)*node;
""")
V5 = """    u32 *sourceData = (u32 *)((u8 *)source + uvAnimMaterialOffset);
    u32 *destData = (u32 *)((u8 *)dest + uvAnimMaterialOffset);
    u32 slot;
    s32 ok = 1;

    for (slot = 0; slot < 8; slot++) {
        u32 *node = (u32 *)sourceData[2 + slot];
        if (node != NULL) {
            u32 *anim = (u32 *)*node;
            destData[2 + slot] = fn_804779DC(fn_804779A8(anim), *(u32 *)(*anim + 4));
            if (destData[2 + slot] != 0) {
                fn_80477BF0((u32 *)destData[2 + slot], node);
                fn_80454618(anim);
            } else {
                ok = 0;
                break;
            }
        } else {
            destData[2 + slot] = 0;
        }
    }
    if (!ok) {
        u32 i;
        for (i = 0; i < slot; i++) {
            if (destData[2 + i] != 0) {
                fn_8045459C((u32 *)*(u32 *)destData[2 + i]);
                fn_80477A8C(destData[2 + i]);
            }
        }
        return NULL;
    }
    return dest;
"""
BODIES = {"fn_80453C04": {"v5": V5}}
B = BODIES["fn_80453C04"]
B["v6"] = V5.replace("""    u32 *sourceData = (u32 *)((u8 *)source + uvAnimMaterialOffset);
    u32 *destData = (u32 *)((u8 *)dest + uvAnimMaterialOffset);
""", """    u32 *destData = (u32 *)((u8 *)dest + uvAnimMaterialOffset);
    u32 *sourceData = (u32 *)((u8 *)source + uvAnimMaterialOffset);
""")
