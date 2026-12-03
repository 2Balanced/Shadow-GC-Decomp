OLD = """        case 0x20: {
            u32 cur;
            u32 nxt;
            s32 bits;
            u32 *ptr;
            u32 top;
            u32 w0;
            u32 w1;

            sj->vtbl->get(sj, 1, 0x7FFFFFFF, &h->ck);
            BS_OPEN(h->ck.data);
            fn_803D86FC(h, h->ck.data, h->ck.len);
            fn_803CAEE4(&h->ck, (u8 *)(ptr - 2) + ((bits + 7) >> 3) - h->ck.data, &h->ck, &rest2);
            sj->vtbl->unget(sj, 0, &h->ck);
            sj->vtbl->put(sj, 1, &rest2);
            SearchStartCode(sj);
            break;
        }"""
CALL = """        case 0x20:
            MpvUserData(h, sj, &rest2);
            break;"""
CALL2 = """        case 0x20:
            MpvUserData(h, sj);
            break;"""
FN = "s32 fn_803D9580(MpvHn hn, SjObj *sj) {"
def body(decl, restp=True):
    return ("static inline void MpvUserData(MpvHandle *h, SjObj *sj" + (", SjChunk *rest2" if restp else "") + ") {\n" + decl +
"""
    sj->vtbl->get(sj, 1, 0x7FFFFFFF, &h->ck);
    BS_OPEN(h->ck.data);
    fn_803D86FC(h, h->ck.data, h->ck.len);
    fn_803CAEE4(&h->ck, (u8 *)(ptr - 2) + ((bits + 7) >> 3) - h->ck.data, &h->ck, """ + ("rest2" if restp else "&rest2") + """);
    sj->vtbl->unget(sj, 0, &h->ck);
    sj->vtbl->put(sj, 1, """ + ("rest2" if restp else "&rest2") + """);
    SearchStartCode(sj);
}

""")
D1 = "    u32 cur;\n    u32 nxt;\n    u32 *ptr;\n    s32 bits;\n    u32 top;\n    u32 w0;\n    u32 w1;\n"
D2 = "    u32 cur;\n    u32 nxt;\n    s32 bits;\n    u32 *ptr;\n    u32 top;\n    u32 w0;\n    u32 w1;\n"
D3 = "    u32 *ptr;\n    s32 bits;\n    u32 cur;\n    u32 nxt;\n    u32 top;\n    u32 w0;\n    u32 w1;\n"
D4 = "    u32 cur;\n    u32 nxt;\n    u32 top;\n    u32 w0;\n    u32 w1;\n    u32 *ptr;\n    s32 bits;\n"
R = "    SjChunk rest2;\n"
REPL = {}
for n, d in (("1", D1), ("2", D2), ("3", D3), ("4", D4)):
    REPL["d" + n] = [(OLD, CALL), (FN, body(d) + FN)]
    REPL["e" + n] = [(OLD, CALL2), (FN, body(R + d, False) + FN)]
    REPL["f" + n] = [(OLD, CALL2), (FN, body(d + R, False) + FN)]
SCORE = ["fn_803D9580"]
