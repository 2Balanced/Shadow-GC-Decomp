import itertools
SCORE = ["fn_803F4084"]
exec(open("probes/CRI_sfd_mpv_w57c2p.py").read().split("D = {")[0])
DL = {"i": "    s32 i;\n", "c": "    s32 count;\n", "s": "    s32 size;\n", "u": "    u32 buf;\n", "b": "    SfdMpvBuf *b;\n"}
ST = "    buf = (u32)lbl_805CB5F4;\n    b = &hn->work->bufs;\n    size = lbl_805CB5EC;\n    count = lbl_805CB5F0;\n"
REPL = {}
for perm in itertools.permutations("icsub"):
    d = "".join(DL[x] for x in perm) + ST
    REPL["p" + "".join(perm)] = [(INL, mk(d) + INL), (CALL, "        SfdMpvSetLibBuf(hn);")]
