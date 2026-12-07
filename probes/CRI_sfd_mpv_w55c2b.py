SCORE = ["fn_803F4084", "fn_803F83FC"]
OC = """    if (fn_803F9BE0() != 0) {
        SfdMpvSetBuf(hn, lbl_805CB5F4, lbl_805CB5F0, lbl_805CB5EC);
    }
    return 0;
}
"""
BODY = """    if (buf == NULL || count == 0 || size == 0) {
        SfdMpvClrBuf(b);
    } else if (count < hn->x02C + 3) {
        fn_803F1478(hn, 0xFF000F1D);
    } else {
        b->buf = buf;
        b->count = count;
        b->size = size;
        b->pair[0].p = buf;
        buf += size;
        b->pair[0].len = 0;
        count--;
        for (i = 0; i < ((count < 16) ? count : 16); i++) {
            b->pair[i + 1].p = buf;
            buf += size;
            b->pair[i + 1].len = 0;
        }
    }
"""
V1 = """    if (fn_803F9BE0() != 0) {
        u8 *buf = lbl_805CB5F4;
        s32 count = lbl_805CB5F0;
        s32 size = lbl_805CB5EC;
        SfdMpvBuf *b = &hn->work->bufs;
        s32 i;
""" + BODY + """    }
    return 0;
}
"""
V2 = """    if (fn_803F9BE0() != 0) {
        SfdMpvBuf *b = &hn->work->bufs;
        u8 *buf = lbl_805CB5F4;
        s32 count = lbl_805CB5F0;
        s32 size = lbl_805CB5EC;
        s32 i;
""" + BODY + """    }
    return 0;
}
"""
V3 = """    if (fn_803F9BE0() != 0) {
        s32 i;
        SfdMpvBuf *b = &hn->work->bufs;
        u8 *buf = lbl_805CB5F4;
        s32 count = lbl_805CB5F0;
        s32 size = lbl_805CB5EC;
""" + BODY + """    }
    return 0;
}
"""
REPL = {"v1": [(OC, V1)], "v2": [(OC, V2)], "v3": [(OC, V3)]}
