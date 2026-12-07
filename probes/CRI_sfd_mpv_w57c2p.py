SCORE = ["fn_803F4084", "fn_803F83FC"]
exec(open("probes/CRI_sfd_mpv_w57c2c.py").read().split("REPL =")[0])
SRC = open("src/CRI/sfd_mpv.c", "rb").read().decode().replace("\r\n", "\n")
INL = "static inline s32 SfdMpvSetBuf(SfdMpvHn *hn, u8 *buf, s32 count, s32 size) {"
a = SRC.index(INL); b = SRC.index("\n}\n", a) + 3
body = SRC[a:b]
CALL = "        SfdMpvSetBuf(hn, lbl_805CB5F4, lbl_805CB5F0, lbl_805CB5EC);"
AU = A.replace("b->pair[0].p = buf;", "b->pair[0].p = (u8 *)buf;").replace("b->pair[i + 1].p = buf;", "b->pair[i + 1].p = (u8 *)buf;")
def mk(decl):
    U = body.replace(O, AU).replace("b->buf = buf;", "b->buf = (u8 *)buf;").replace("if (buf == NULL ||", "if (buf == 0 ||").replace("    u8 *p;\n", "")
    U = U.replace("SfdMpvSetBuf(SfdMpvHn *hn, u8 *buf, s32 count, s32 size) {\n    SfdMpvBuf *b = &hn->work->bufs;\n    s32 i;\n", "SfdMpvSetLibBuf(SfdMpvHn *hn) {\n" + decl)
    return U
D = {
 "d1": "    SfdMpvBuf *b = &hn->work->bufs;\n    s32 i;\n    u32 buf = (u32)lbl_805CB5F4;\n    s32 count = lbl_805CB5F0;\n    s32 size = lbl_805CB5EC;\n",
 "d2": "    s32 i;\n    u32 buf = (u32)lbl_805CB5F4;\n    SfdMpvBuf *b = &hn->work->bufs;\n    s32 size = lbl_805CB5EC;\n    s32 count = lbl_805CB5F0;\n",
 "d3": "    u32 buf = (u32)lbl_805CB5F4;\n    SfdMpvBuf *b = &hn->work->bufs;\n    s32 size = lbl_805CB5EC;\n    s32 count = lbl_805CB5F0;\n    s32 i;\n",
 "d4": "    s32 i;\n    SfdMpvBuf *b;\n    u32 buf;\n    s32 count;\n    s32 size;\n    buf = (u32)lbl_805CB5F4;\n    b = &hn->work->bufs;\n    size = lbl_805CB5EC;\n    count = lbl_805CB5F0;\n",
 "d5": "    s32 i;\n    s32 count;\n    s32 size;\n    u32 buf;\n    SfdMpvBuf *b;\n    buf = (u32)lbl_805CB5F4;\n    b = &hn->work->bufs;\n    size = lbl_805CB5EC;\n    count = lbl_805CB5F0;\n",
}
REPL = {}
for k, d in D.items():
    REPL[k] = [(INL, mk(d) + INL), (CALL, "        SfdMpvSetLibBuf(hn);")]
