# Wave 49 (agent c4): fn_803D9580's user-data case, the bit position (retail r29).
NL = chr(10)
_S = open("src/CRI/mpv_dec.c", encoding="utf-8").read()
_i = _S.index("            BS_OPEN(h->ck.data);" + NL + "            fn_803D86FC(h, h->ck.data, h->ck.len);")
OLD = "            BS_OPEN(h->ck.data);\n            fn_803D86FC(h, h->ck.data, h->ck.len);\n"
assert _S.count(OLD) == 1
EXP = """            ptr = (u32 *)((u32)h->ck.data & ~3);
            bits = %s;
            w0 = ptr[0];
            w1 = ptr[1];
            w0 <<= bits;
            if (bits != 0) {
                cur = w1 << bits;
                top = w0 | (w1 >> (32 - bits));
            } else {
                top = w0;
                cur = w1;
            }
            nxt = ptr[2];
            ptr += 3;
            fn_803D86FC(h, h->ck.data, h->ck.len);
"""
INL1 = "static inline s32 MpvBsPos(u8 *p, u32 *w) {\n    return ((u32)p - (u32)w) << 3;\n}\n\n"
INL2 = "static inline u32 MpvBsPos(u8 *p, u32 *w) {\n    return ((u32)p - (u32)w) << 3;\n}\n\n"
INL3 = "static inline s32 MpvBsPos(u32 *w, u8 *p) {\n    return ((u32)p - (u32)w) << 3;\n}\n\n"
ANCH = "/* The bit reader (as in mpv_api.c"
REPL = {
    "exp": [(OLD, EXP % "((u32)h->ck.data - (u32)ptr) << 3")],
    "inl1": [(ANCH, INL1 + ANCH), (OLD, EXP % "MpvBsPos(h->ck.data, ptr)")],
    "inl2": [(ANCH, INL2 + ANCH), (OLD, EXP % "MpvBsPos(h->ck.data, ptr)")],
    "inl3": [(ANCH, INL3 + ANCH), (OLD, EXP % "MpvBsPos(ptr, h->ck.data)")],
}
SCORE = ["fn_803D9580"]
