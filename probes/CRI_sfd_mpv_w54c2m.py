import re as _re
# wrap each call result in the given functions' text in SfdMpvResult(...), one site per variant
SCORE = ["fn_803F6DB8", "fn_803F4084"]
_T = open("src/CRI/sfd_mpv.c").read()
def region(start, end_marker="\n}\n"):
    i = _T.index(start)
    j = _T.index(end_marker, i) + len(end_marker)
    return _T[i:j]
REGS = [region("static inline s32 SfdMpvSkipDec("), region("s32 fn_803F6DB8(SfdMpvHn *hn, s32 len, s32 code, s32 flag, s32 *more) {"), region("s32 fn_803F4084(SfdMpvHn *hn) {"), region("static inline s32 SfdMpvSetBuf(")]
REPL = {}
pat = _re.compile(r"(?<![\w>.])(fn_[0-9A-F]{8})\(")
for ri, R in enumerate(REGS):
    k = 0
    for m in pat.finditer(R):
        # find matching paren
        d = 0
        for e in range(m.end() - 1, len(R)):
            if R[e] == "(":
                d += 1
            elif R[e] == ")":
                d -= 1
                if d == 0:
                    break
        call = R[m.start():e + 1]
        pre = R[max(0, m.start() - 12):m.start()]
        if R[:m.start()].rstrip().endswith("s32") or "803EF370" in call or "803DA2D8" in call or pre.rstrip().endswith(";") or pre.rstrip().endswith("{") or pre.rstrip().endswith("}"):
            continue  # statement call, result unused
        newR = R[:m.start()] + "SfdMpvResult(" + call + ")" + R[e + 1:]
        REPL["r%d_%d_%s" % (ri, k, m.group(1)[3:])] = [(R, newR)]
        k += 1
