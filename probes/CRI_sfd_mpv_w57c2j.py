SCORE = ["fn_803F4084", "fn_803F83FC"]
exec(open("probes/CRI_sfd_mpv_w57c2c.py").read().split("REPL =")[0])
SRC = open("src/CRI/sfd_mpv.c", "rb").read().decode().replace("\r\n", "\n")
INL = "static inline s32 SfdMpvSetBuf(SfdMpvHn *hn, u8 *buf, s32 count, s32 size) {"
a = SRC.index(INL); b = SRC.index("\n}\n", a) + 3
body = SRC[a:b]
W1 = """    b->pair[0].p = (u8 *)buf;
    buf += size;
    b->pair[0].len = 0;
    count--;
    p = (u8 *)buf;
    for (i = 0; i < ((count < 16) ? count : 16); i++) {
        b->pair[i + 1].p = p;
        p += size;
        b->pair[i + 1].len = 0;
    }"""
def mk(t, loop, swap=False):
    U = body.replace("u8 *buf, s32 count", t + " buf, s32 count").replace("b->buf = buf;", "b->buf = (u8 *)buf;").replace(O, loop).replace("if (buf == NULL ||", "if (buf == 0 ||")
    if swap:
        U = U.replace("    s32 i;\n    u8 *p;\n", "    u8 *p;\n    s32 i;\n")
    return U
AU = A.replace("b->pair[0].p = buf;", "b->pair[0].p = (u8 *)buf;").replace("b->pair[i + 1].p = buf;", "b->pair[i + 1].p = (u8 *)buf;")
CALLS = [("SfdMpvSetBuf(hn, buf, count, size)", "SfdMpvSetBuf(hn, (u32)buf, count, size)"), ("SfdMpvSetBuf(hn, lbl_805CB5F4,", "SfdMpvSetBuf(hn, (u32)lbl_805CB5F4,")]
REPL = {}
REPL["W1"] = [(body, mk("u32", W1))] + CALLS
REPL["W1s"] = [(body, mk("u32", W1, True))] + CALLS
REPL["As"] = [(body, mk("u32", AU, True))] + CALLS
REPL["Ws32"] = [(body, mk("s32", W1))] + [(x, y.replace("u32", "s32")) for x, y in CALLS]
