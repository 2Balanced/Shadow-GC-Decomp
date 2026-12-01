"""Wave 47 (g2): fn_80411DEC with PassesPoint written out (its hit a local of the function, so a
low index: the allocator trace's what-if gives retail's r22 for it and r26 for type & 0x4000)."""
SCORE = ["fn_80411DEC"]
NL = chr(10)
_src = open("src/Game/SonicteamMotionBank.cpp").read()
_a = _src.index("inline int PassesPoint(")
_b = _src.index("    int hit = 0;" + NL, _a) + len("    int hit = 0;" + NL)
_e = _src.index("    return hit;" + NL, _b)
BODY = _src[_b:_e]
F = "int fn_80411DEC(u16 id, u16 type, MotionFrames *frames, void *params, int stopped) {" + NL
_f = _src.index(F)
CALL = "                if (PassesPoint(frames, event, stopped)) {" + NL
assert _src.index(CALL, _f) > _f
def inl(indent):
    return "".join((indent + l if l else l) for l in BODY.split(NL)[:-1]) 
def body(ind):
    return NL.join(("            " + l) if l.strip() else l for l in BODY.split(NL)) 
W = NL.join(("            " + l) if l.strip() else l for l in BODY.rstrip(NL).split(NL)) + NL
def at_call(decl):
    return (decl + "                hit = 0;" + NL + W + "                if (hit) {" + NL)
FN = _src[_f:_src.index(NL + "}" + NL, _f) + 3]
def mk(fn):
    return [(FN, fn)]
REPL = {
    "out_local": mk(FN.replace(CALL, at_call("                int hit;" + NL))),
    "out_top": mk(FN.replace("    int found = 0;" + NL, "    int found = 0;" + NL + "    int hit;" + NL).replace(CALL, at_call(""))),
    "out_top2": mk(FN.replace("    MotionBankEvent *event;" + NL, "    int hit;" + NL + "    MotionBankEvent *event;" + NL).replace(CALL, at_call(""))),
    "out_last": mk(FN.replace("    int found = 0;" + NL, "    int found = 0;" + NL + "    int hit;" + NL).replace(CALL, at_call(""))),
}
D = "int fn_80411DEC(u16 id, u16 type, MotionFrames *frames, void *params, int stopped)"
CMP = "        if ((u32)event->m_type == (u32)type) {" + NL
BASE = FN.replace(CALL, at_call("                int hit;" + NL))
def ti(cmp, t="int"):
    fn = BASE.replace(D, D.replace("u16 type", t + " type")).replace(CMP, "        if (" + cmp + ") {" + NL)
    return [(FN, fn), (D + ";", D.replace("u16 type", t + " type") + ";")]
REPL.update({
    "int_a": ti("event->m_type == (u16)type"),
    "int_b": ti("(u16)type == event->m_type"),
    "int_c": ti("(u32)event->m_type == (u16)type"),
    "int_d": ti("(u32)event->m_type == (u32)(u16)type"),
    "int_e": ti("event->m_type == (type & 0xFFFF)"),
    "u32_a": ti("event->m_type == (u16)type", "u32"),
    "u32_b": ti("(u32)event->m_type == (u32)(u16)type", "u32"),
    "int_f": ti("(int)event->m_type == (u16)type"),
})
INL = "inline u16 MotionType(int type) {" + NL + "    return type;" + NL + "}" + NL + NL
REPL.update({
    "int_h": ti("(u16)type == (u16)event->m_type"),
    "int_j": ti("(u16)event->m_type == (u16)type"),
    "int_k": ti("event->m_type == (u16)(type & 0xFFFF)"),
    "int_l": ti("event->m_type == (u32)(type & 0xFFFF)"),
    "int_m": ti("(u32)event->m_type == (type & 0xFFFF)"),
    "int_n": ti("(u32)event->m_type == ((u32)type & 0xFFFF)"),
    "int_inl": [(a, b.replace("int fn_80411DEC(u16 id, int type", INL + "int fn_80411DEC(u16 id, int type", 1) if a == FN else b) for a, b in ti("event->m_type == MotionType(type)")],
})
A8 = "            if (type & 0x8000) {" + NL
A4 = "            } else if (type & 0x4000) {" + NL
assert A8 in BASE and A4 in BASE
REPL.update({
    "cse_both": [(FN, BASE.replace(A8, A8.replace("type &", "(u32)type &")).replace(A4, A4.replace("type &", "(u32)type &")))],
    "cse_8": [(FN, BASE.replace(A8, A8.replace("type &", "(u32)type &")))],
    "cse_4": [(FN, BASE.replace(A4, A4.replace("type &", "(u32)type &")))],
    "cse_int8": [(FN, BASE.replace(A8, A8.replace("type &", "(int)type &")))],
    "cse_int4": [(FN, BASE.replace(A4, A4.replace("type &", "(int)type &")))],
})
def c4(expr):
    return [(FN, BASE.replace(A4, "            } else if (" + expr + ") {" + NL))]
REPL.update({
    "c4_int": c4("(int)((u32)type & 0x4000)"),
    "c4_s32": c4("(s32)((u32)type & 0x4000)"),
    "c4_s32b": c4("(s32)(u32)type & 0x4000"),
    "c4_intb": c4("(int)(u32)type & 0x4000"),
    "c4_ne": c4("((s32)(u32)type & 0x4000) != 0"),
})
