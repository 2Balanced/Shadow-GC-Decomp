SCORE = ["fn_803FBE08"]
CALL = "TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);"
H = "static inline void TimeInfoUpdate(SfdHn *hn, SfdTimeInfo *ti, s32 *cfg) {"
CF = "cfg[1] == -3"
REPL = {"base": []}
REPL["u1"] = [(CALL, "TimeInfoUpdate(hn, hn->tinfo, (s32 *)((u32)hn + 0x3554));")]
REPL["u2"] = [(H, H.replace("s32 *cfg", "u32 cfg")), (CF, "((s32 *)cfg)[1] == -3"), (CALL, "TimeInfoUpdate(hn, hn->tinfo, (u32)&hn->f_3554);")]
REPL["u3"] = [(H, H.replace("s32 *cfg", "u32 cfg")), (CF, "*(s32 *)(cfg + 4) == -3"), (CALL, "TimeInfoUpdate(hn, hn->tinfo, (u32)&hn->f_3554);")]
REPL["u4"] = [(H, H.replace("s32 *cfg", "u32 cfg")), (CF, "*(s32 *)(cfg + 4) == -3"), (CALL, "TimeInfoUpdate(hn, hn->tinfo, (u32)hn + 0x3554);")]
REPL["u5"] = [(H, H.replace("s32 *cfg", "s32 cfg")), (CF, "((s32 *)cfg)[1] == -3"), (CALL, "TimeInfoUpdate(hn, hn->tinfo, (s32)&hn->f_3554);")]
REPL["v1"] = [(H, H.replace("s32 *cfg", "volatile s32 *cfg")), (CALL, "TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);")]
REPL["v2"] = [(H, H.replace("s32 *cfg", "const s32 *cfg"))]
REPL["v3"] = [(H, H.replace("s32 *cfg", "s32 * const cfg"))]
REPL["v4"] = [(H, H.replace("s32 *cfg", "const s32 * const cfg"))]
REPL["v5"] = [(H, H.replace("s32 *cfg", "volatile s32 *cfg")), (CALL, "TimeInfoUpdate(hn, hn->tinfo, (volatile s32 *)&hn->f_3554);")]
# cfg points at 0x3550 block? use index 2 relative to tinfo
