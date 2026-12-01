DECL = """            u32 cur;
            u32 nxt;
            s32 bits;
            u32 *ptr;
            u32 top;
            u32 w0;
            u32 w1;

"""
BODY = """            sj->vtbl->get(sj, 1, 0x7FFFFFFF, &h->ck);
            BS_OPEN(h->ck.data);
            fn_803D86FC(h, h->ck.data, h->ck.len);
            fn_803CAEE4(&h->ck, (u8 *)(ptr - 2) + ((bits + 7) >> 3) - h->ck.data, &h->ck, &rest2);
            sj->vtbl->unget(sj, 0, &h->ck);
            sj->vtbl->put(sj, 1, &rest2);
            SearchStartCode(sj);
"""
OLD = "        case 0x20: {\n" + DECL + BODY + "            break;\n        }\n"
FN = "s32 fn_803D9580(MpvHn hn, SjObj *sj) {\n"
def inl(decl_order, restp):
    d = "".join("    %s;\n" % x for x in decl_order)
    b = BODY.replace("            ", "    ")
    if restp:
        b = b.replace("&rest2", "rest")
        sig = "static void MpvUserData(MpvHandle *h, SjObj *sj, SjChunk *rest) {\n"
        call = "            MpvUserData(h, sj, &rest2);\n"
    else:
        sig = "static void MpvUserData(MpvHandle *h, SjObj *sj) {\n"
        d += "    SjChunk rest2;\n"
        call = "            MpvUserData(h, sj);\n"
    return [(OLD, "        case 0x20: {\n" + call + "            break;\n        }\n"), (FN, sig + d + "\n" + b + "}\n\n" + FN)]
base = ["u32 cur", "u32 nxt", "s32 bits", "u32 *ptr", "u32 top", "u32 w0", "u32 w1"]
alt = ["u32 cur", "u32 nxt", "u32 *ptr", "s32 bits", "u32 top", "u32 w0", "u32 w1"]
REPL = {"i1": inl(base, True), "i2": inl(alt, True), "i3": inl(base, False), "i4": inl(alt, False)}
SCORE = ["fn_803D9580"]
SSC_BODY = """            {
                SjChunk sck;
                SjChunk srest;
                char *sp;

                for (;;) {
                    sj->vtbl->get(sj, 1, 0x7FFFFFFF, &sck);
                    if (sck.len < 4) {
                        sj->vtbl->put(sj, 1, &sck);
                        type = 0;
                        goto send;
                    }
                    sp = fn_803D7038((char *)sck.data, sck.len, 0xFFFFFFFF);
                    if (sp != NULL) {
                        break;
                    }
                    fn_803CAEE4(&sck, sck.len - 3, &sck, &srest);
                    sj->vtbl->unget(sj, 0, &sck);
                    sj->vtbl->put(sj, 1, &srest);
                }
                type = fn_803D7224((u8 *)sp);
                fn_803CAEE4(&sck, sp - (char *)sck.data, &sck, &srest);
                sj->vtbl->unget(sj, 0, &sck);
                sj->vtbl->put(sj, 1, &srest);
            }
        send:
"""
W = ("        do {\n            type = SearchStartCode(sj);\n", "        do {\n" + SSC_BODY)
REPL = {"w1": [W], "w2": REPL["i2"] + [W], "w3": REPL["i1"] + [W]}
