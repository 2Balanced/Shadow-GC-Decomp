import re as _re
SCORE = ["fn_803F3CF4","fn_803F42F4","fn_803F5134","fn_803F5858","fn_803F5F78","fn_803F6A70","fn_803F6DB8","fn_803F7368","fn_803F770C"]
_T = open("src/CRI/sfd_mpv.c").read()
def region(start):
    i = _T.index(start)
    j = _T.index("\n}\n", i) + 3
    return _T[i:j]
HEADS = ["s32 fn_803F3CF4(SfdMpvHn *hn, SfdMpvWork *w) {", "s32 fn_803F42F4(SfdMpvHn *hn, void *sj, u32 mask) {",
         "s32 fn_803F5134(SfdMpvHn *hn, SfdMpvSeq *pic) {", "s32 fn_803F5F78(SfdMpvHn *hn, SfdChunk *ck, SfdSj *sj, s32 code, s32 *res) {",
         "s32 fn_803F6A70(SfdMpvHn *hn, SfdSj *sj) {", "s32 fn_803F7368(SfdSjInfo *si, u32 code, u8 *q) {",
         "s32 fn_803F770C(SfdMpvHn *hn, s32 *len, s32 *pcode, s32 *more) {"]
REPL = {}
pat = _re.compile(r"(?<![\w>.])(fn_[0-9A-F]{8})\(")
for ri, h in enumerate(HEADS):
    R = region(h)
    k = 0
    for m in pat.finditer(R):
        if m.start() < len(h):
            continue
        d = 0
        for e in range(m.end() - 1, len(R)):
            if R[e] == "(":
                d += 1
            elif R[e] == ")":
                d -= 1
                if d == 0:
                    break
        call = R[m.start():e + 1]
        pre = R[max(0, m.start() - 12):m.start()].rstrip()
        if pre.endswith(";") or pre.endswith("{") or pre.endswith("}") or pre.endswith("*/"):
            continue
        newR = R[:m.start()] + "SfdMpvResult(" + call + ")" + R[e + 1:]
        REPL["w%d_%d_%s" % (ri, k, m.group(1)[6:])] = [(R, newR)]
        k += 1
