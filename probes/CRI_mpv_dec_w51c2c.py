OLD = """        do {
            type = SearchStartCode(sj);
            if (type == 0) {"""
def new(decl):
    return """        do {
            {
""" + decl + """
                for (;;) {
                    sj->vtbl->get(sj, 1, 0x7FFFFFFF, &sck);
                    if (sck.len < 4) {
                        sj->vtbl->put(sj, 1, &sck);
                        type = 0;
                        goto found;
                    }
                    p = fn_803D7038((char *)sck.data, sck.len, 0xFFFFFFFF);
                    if (p != NULL) {
                        break;
                    }
                    fn_803CAEE4(&sck, sck.len - 3, &sck, &srest);
                    sj->vtbl->unget(sj, 0, &sck);
                    sj->vtbl->put(sj, 1, &srest);
                }
                type = fn_803D7224((u8 *)p);
                fn_803CAEE4(&sck, p - (char *)sck.data, &sck, &srest);
                sj->vtbl->unget(sj, 0, &sck);
                sj->vtbl->put(sj, 1, &srest);
            }
        found:
            if (type == 0) {"""
PB = """            u32 cur;
            u32 nxt;
            s32 bits;
            u32 *ptr;
            u32 top;
            u32 w0;
            u32 w1;

            sj->vtbl->get(sj, 1, 0x7FFFFFFF, &h->ck);
            BS_OPEN(h->ck.data);
            fn_803D86FC"""
PA = PB.replace("            s32 bits;\n            u32 *ptr;\n", "            u32 *ptr;\n            s32 bits;\n")
D1 = "                SjChunk sck;\n                SjChunk srest;\n                char *p;\n"
D2 = "                SjChunk srest;\n                SjChunk sck;\n                char *p;\n"
REPL = {
    "g1": [(OLD, new(D1))],
    "g2": [(OLD, new(D2))],
    "g3": [(OLD, new(D1)), (PB, PA)],
    "g4": [(OLD, new(D2)), (PB, PA)],
}
SCORE = ["fn_803D9580"]
