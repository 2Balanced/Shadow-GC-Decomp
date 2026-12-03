OLD = """            u32 cur;
            u32 nxt;
            s32 bits;
            u32 *ptr;
            u32 top;
            u32 w0;
            u32 w1;

            sj->vtbl->get(sj, 1, 0x7FFFFFFF, &h->ck);
            BS_OPEN(h->ck.data);"""
NEW1 = """            u32 cur;
            u32 nxt;
            u32 *ptr;
            s32 bits;
            u32 top;
            u32 w0;
            u32 w1;

            sj->vtbl->get(sj, 1, 0x7FFFFFFF, &h->ck);
            BS_OPEN(h->ck.data);"""
REPL = {
    "c1": [(OLD, NEW1)],
}
SCORE = ["fn_803D9580"]
