SCORE = ["fn_803F4084", "fn_803F83FC"]
exec(open("probes/CRI_sfd_mpv_w57c2c.py").read().split("REPL =")[0])
F0 = "s32 fn_803F4084(SfdMpvHn *hn) {"
CALL = "        SfdMpvSetBuf(hn, lbl_805CB5F4, lbl_805CB5F0, lbl_805CB5EC);"
FE = CALL + "\n    }\n    return 0;\n}\n"
INL = "static inline s32 SfdMpvSetBuf(SfdMpvHn *hn, u8 *buf, s32 count, s32 size) {"
def wrap(pr):
    return [(F0, "#pragma push\n#pragma " + pr + "\n" + F0), (FE, FE + "#pragma pop\n")]
REPL = {}
for pr in ["opt_strength_reduction off", "opt_loop_invariants off", "opt_unroll_loops off", "opt_lifetimes off", "opt_common_subs off"]:
    k = pr.split()[0][4:8]
    REPL["A_" + k] = [(O, A)] + wrap(pr)
# a copy of the inline for 4084 with the in-place add
INL2 = A.replace("    b->pair[0].p = buf;", "    b->pair[0].p = buf;")
import re
SRC = open("src/CRI/sfd_mpv.c", "rb").read().decode().replace("\r\n", "\n")
a = SRC.index(INL)
b = SRC.index("\n}\n", a) + 3
body = SRC[a:b]
bodyA = body.replace(O, A).replace("SfdMpvSetBuf(", "SfdMpvSetBufA(")
bodyA2 = body.replace(O, A2).replace("SfdMpvSetBuf(", "SfdMpvSetBufA(")
bodyA4 = body.replace(O, A).replace("SfdMpvSetBuf(SfdMpvHn *hn, u8 *buf, s32 count, s32 size) {", "SfdMpvSetBufA(SfdMpvHn *hn) {\n    u8 *buf = lbl_805CB5F4;\n    s32 count = lbl_805CB5F0;\n    s32 size = lbl_805CB5EC;")
REPL["dupA"] = [(INL, bodyA + INL), (CALL, "        SfdMpvSetBufA(hn, lbl_805CB5F4, lbl_805CB5F0, lbl_805CB5EC);")]
REPL["dupA2"] = [(INL, bodyA2 + INL), (CALL, "        SfdMpvSetBufA(hn, lbl_805CB5F4, lbl_805CB5F0, lbl_805CB5EC);")]
REPL["dupA4"] = [(INL, bodyA4 + INL), (CALL, "        SfdMpvSetBufA(hn);")]
REPL["loc"] = [(CALL, "        u8 *buf = lbl_805CB5F4;\n        SfdMpvSetBuf(hn, buf, lbl_805CB5F0, lbl_805CB5EC);")]
REPL["dupAloc"] = [(INL, bodyA + INL), (CALL, "        u8 *buf = lbl_805CB5F4;\n        SfdMpvSetBufA(hn, buf, lbl_805CB5F0, lbl_805CB5EC);")]
