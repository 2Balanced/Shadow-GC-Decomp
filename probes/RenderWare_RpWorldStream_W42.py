"""Wave 42, RenderWare/RpWorldStream: fn_804552AC (plane sector reader) rewritten from retail."""
SYMBOLS = {"fn_804552AC": "u32 *fn_804552AC(void *stream, u8 **cursor, u32 *object, u32 flags) {"}
CHILD = """        if (fn_8047CF50(stream, TYPE, NULL, &version) == 0) {
            status = 0;
        }
        if (status != 0 && (version < 0x00035000 || version > 0x00037002)) {
            u32 error[2];
            error[0] = 2;
            error[1] = fn_8047DC28(0x80000004);
            fn_8047DB84(error);
            status = 0;
        }
        if (status != 0) {
            if ((base[SLOT] = (u32)READER(stream, cursor, object, flags)) == 0) {
                status = 0;
            }
        }
"""
def child(t, slot, reader):
    return CHILD.replace("TYPE", str(t)).replace("SLOT", str(slot)).replace("READER", reader)
V1 = """    u32 *base;
    s32 status = 1;
    u32 length;
    u32 version;
    u32 header[6];

    if (fn_8047CF50(stream, 1, &length, &version) == 0) {
        return NULL;
    }
    if (version < 0x00035000 || version > 0x00037002) {
        u32 error[2];
        error[0] = 2;
        error[1] = fn_8047DC28(0x80000004);
        fn_8047DB84(error);
        return NULL;
    }
    memset(header, 0, 24);
    if (fn_80480D4C(stream, header, length) != length) {
        return NULL;
    }
    fn_8047D254(header, 24);
    ALLOC
    if (base == NULL) {
        RWCPP17_ERROR13(24);
        return NULL;
    }
    base[0] = header[0];
    ((f32 *)base)[1] = ((f32 *)header)[1];
    if ((flags & 0x40000000) != 0) {
        ((f32 *)base)[4] = ((f32 *)header)[4];
        ((f32 *)base)[5] = ((f32 *)header)[5];
    } else {
        ((f32 *)base)[4] = ((f32 *)header)[1];
        ((f32 *)base)[5] = ((f32 *)header)[1];
    }
    if (header[2] != 0) {
""" + child(9, 2, "fn_80454CE4") + """    } else {
""" + child(10, 2, "fn_804552AC") + """    }
    if (status != 0) {
        if (header[3] != 0) {
""" + child(9, 3, "fn_80454CE4").replace("\n        ", "\n            ").replace("        if (fn_8047CF50", "            if (fn_8047CF50", 1) + """        } else {
""" + child(10, 3, "fn_804552AC").replace("\n        ", "\n            ").replace("        if (fn_8047CF50", "            if (fn_8047CF50", 1) + """        }
    }
    if (status != 0) {
        return base;
    }
    if (base[2] != 0) {
        if ((((u8 *)object)[3] & 1) != 0) {
            fn_8045F6E0((u32 *)base[2]);
        } else {
            fn_8045F7D0((u32 *)base[2]);
        }
        base[2] = 0;
    }
    return NULL;
"""
A1 = """    base = (u32 *)*cursor;
    *cursor += 24;
"""
A2 = """    base = (u32 *)WorldStreamAlloc(cursor, 24);
"""
HELPER = """static inline void *WorldStreamAlloc(u8 **cursor, u32 size) {
    void *memory = *cursor;
    *cursor += size;
    return memory;
}

"""
BODIES = {"fn_804552AC": {"a1": V1.replace("    ALLOC\n", A1), "a2": V1.replace("    ALLOC\n", A2)}}
XTRA = {"fn_804552AC": HELPER}
B = V1.replace("    ALLOC\n", A2).replace("    u32 header[6];\n", "    s32 header[6];\n").replace("""    if (status != 0) {
        return base;
    }
    if (base[2] != 0) {
        if ((((u8 *)object)[3] & 1) != 0) {
            fn_8045F6E0((u32 *)base[2]);
        } else {
            fn_8045F7D0((u32 *)base[2]);
        }
        base[2] = 0;
    }
    return NULL;
""", """    if (status == 0) {
        if (base[2] != 0) {
            if ((((u8 *)object)[3] & 1) != 0) {
                fn_8045F6E0((u32 *)base[2]);
            } else {
                fn_8045F7D0((u32 *)base[2]);
            }
            base[2] = 0;
        }
        return NULL;
    }
    return base;
""")
BODIES = {"fn_804552AC": {"b": B}}
