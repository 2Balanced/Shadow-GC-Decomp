SCORE = ["fn_803F4084", "fn_803F83FC"]
exec(open("probes/CRI_sfd_mpv_w57c2l.py").read().split("REPL = {}")[0])
REPL = {}
REPL["R1"] = [(body, U.replace("    s32 i;\n", "    register s32 i;\n"))] + CALLS
REPL["R4"] = [(body, U.replace("    s32 i;\n", "    s32 i = 0;\n").replace("for (i = 0; i <", "for (; i <"))] + CALLS
U6 = U.replace("SfdMpvSetBuf(SfdMpvHn *hn, u32 buf, s32 count, s32 size)", "SfdMpvSetBuf(u32 buf, SfdMpvHn *hn, s32 count, s32 size)")
C6 = [("SfdMpvSetBuf(hn, buf, count, size)", "SfdMpvSetBuf((u32)buf, hn, count, size)"), ("SfdMpvSetBuf(hn, lbl_805CB5F4,", "SfdMpvSetBuf((u32)lbl_805CB5F4, hn,")]
REPL["R6"] = [(body, U6)] + C6
U7 = U.replace("SfdMpvSetBuf(SfdMpvHn *hn, u32 buf, s32 count, s32 size)", "SfdMpvSetBuf(SfdMpvHn *hn, u32 buf, s32 count, s32 size, s32 i)").replace("    s32 i;\n", "")
C7 = [("SfdMpvSetBuf(hn, buf, count, size)", "SfdMpvSetBuf(hn, (u32)buf, count, size, 0)"), ("SfdMpvSetBuf(hn, lbl_805CB5F4, lbl_805CB5F0, lbl_805CB5EC)", "SfdMpvSetBuf(hn, (u32)lbl_805CB5F4, lbl_805CB5F0, lbl_805CB5EC, 0)")]
REPL["R7"] = [(body, U7)] + C7
U8 = U.replace("SfdMpvSetBuf(SfdMpvHn *hn, u32 buf, s32 count, s32 size)", "SfdMpvSetBuf(SfdMpvHn *hn, s32 i, u32 buf, s32 count, s32 size)").replace("    s32 i;\n", "")
C8 = [("SfdMpvSetBuf(hn, buf, count, size)", "SfdMpvSetBuf(hn, 0, (u32)buf, count, size)"), ("SfdMpvSetBuf(hn, lbl_805CB5F4, lbl_805CB5F0, lbl_805CB5EC)", "SfdMpvSetBuf(hn, 0, (u32)lbl_805CB5F4, lbl_805CB5F0, lbl_805CB5EC)")]
REPL["R8"] = [(body, U8)] + C8
