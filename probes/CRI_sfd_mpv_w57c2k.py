SCORE = ["fn_803F4084", "fn_803F83FC"]
exec(open("probes/CRI_sfd_mpv_w57c2c.py").read().split("REPL =")[0])
SRC = open("src/CRI/sfd_mpv.c", "rb").read().decode().replace("\r\n", "\n")
INL = "static inline s32 SfdMpvSetBuf(SfdMpvHn *hn, u8 *buf, s32 count, s32 size) {"
a = SRC.index(INL); b = SRC.index("\n}\n", a) + 3
body = SRC[a:b]
X1 = """    p = (u32)buf;
    b->pair[0].p = (u8 *)p;
    p += size;
    b->pair[0].len = 0;
    count--;
    for (i = 0; i < ((count < 16) ? count : 16); i++) {
        b->pair[i + 1].p = (u8 *)p;
        p += size;
        b->pair[i + 1].len = 0;
    }"""
X3 = """    b->pair[0].p = (u8 *)(p = (u32)buf);
    p += size;
    b->pair[0].len = 0;
    count--;
    for (i = 0; i < ((count < 16) ? count : 16); i++) {
        b->pair[i + 1].p = (u8 *)p;
        p += size;
        b->pair[i + 1].len = 0;
    }"""
REPL = {}
for nm, lp in [("X1", X1), ("X3", X3)]:
    for t in ["u32", "s32", "u8 *"]:
        l2 = lp if t != "u8 *" else lp.replace("(u32)buf", "buf").replace("(u8 *)p", "p")
        U = body.replace(O, l2).replace("    u8 *p;\n", "    %s%sp;\n" % (t, "" if t.endswith("*") else " "))
        REPL[nm + t[:3].strip()] = [(body, U)]
        U2 = U.replace("    s32 i;\n    %s%sp;\n" % (t, "" if t.endswith("*") else " "), "    %s%sp;\n    s32 i;\n" % (t, "" if t.endswith("*") else " "))
        REPL[nm + t[:3].strip() + "s"] = [(body, U2)]
