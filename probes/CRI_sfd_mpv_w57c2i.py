SCORE = ["fn_803F4084", "fn_803F83FC"]
exec(open("probes/CRI_sfd_mpv_w57c2c.py").read().split("REPL =")[0])
SRC = open("src/CRI/sfd_mpv.c", "rb").read().decode().replace("\r\n", "\n")
INL = "static inline s32 SfdMpvSetBuf(SfdMpvHn *hn, u8 *buf, s32 count, s32 size) {"
a = SRC.index(INL); b = SRC.index("\n}\n", a) + 3
body = SRC[a:b]
U = body.replace("u8 *buf, s32 count", "u32 buf, s32 count").replace("b->buf = buf;", "b->buf = (u8 *)buf;").replace(O, A.replace("b->pair[0].p = buf;", "b->pair[0].p = (u8 *)buf;").replace("b->pair[i + 1].p = buf;", "b->pair[i + 1].p = (u8 *)buf;")).replace("if (buf == NULL ||", "if (buf == 0 ||")
REPL = {"u32": [(body, U), ("SfdMpvSetBuf(hn, buf, count, size)", "SfdMpvSetBuf(hn, (u32)buf, count, size)"), ("SfdMpvSetBuf(hn, lbl_805CB5F4,", "SfdMpvSetBuf(hn, (u32)lbl_805CB5F4,")]}
