SCORE = ["fn_803FB4C0"]
H = """                          u32 end) {
    s32 i;

    for (i = 0; i < n; i++) {
        u32 s = recs[k].pos;
        u32 e = s + recs[k].len;
"""
REPL = {}
REPL["v1"] = [(H, """                          u32 end) {
    u32 s;
    u32 e;
    s32 i;

    for (i = 0; i < n; i++) {
        s = recs[k].pos;
        e = s + recs[k].len;
""")]
REPL["v2"] = [(H, """                          u32 end) {
    s32 i;
    u32 s;
    u32 e;

    for (i = 0; i < n; i++) {
        s = recs[k].pos;
        e = s + recs[k].len;
""")]
REPL["v3"] = [(H, """                          u32 end) {
    s32 i;
    u32 e;
    u32 s;

    for (i = 0; i < n; i++) {
        s = recs[k].pos;
        e = s + recs[k].len;
""")]
REPL["v4"] = [(H, """                          u32 end) {
    s32 i;

    for (i = 0; i < n; i++) {
        u32 e = recs[k].pos + recs[k].len;
        u32 s = recs[k].pos;
""")]
REPL["v5"] = [(H, """                          u32 end, s32 i) {
    for (i = 0; i < n; i++) {
        u32 s = recs[k].pos;
        u32 e = s + recs[k].len;
"""), ("pos, base, size, end);", "pos, base, size, end, 0);")]
REPL["v6"] = [(H, """                          u32 end) {
    s32 i = 0;

    for (; i < n; i++) {
        u32 s = recs[k].pos;
        u32 e = s + recs[k].len;
""")]
import re as _re
OLD = open("src/CRI/sfd_pts.c", encoding="utf-8").read().replace("\r\n", "\n")
_s = OLD.index("s32 fn_803FB4C0(SfdHn *hn, s32 idx, u32 pos, SfdPtsRec *out) {")
_e = OLD.index("\n}\n", _s) + 3
F0 = OLD[_s:_e]
def viaq(body, decl, init):
    b = body.replace("SFD_PTS(hn, idx).", "q->")
    b = b.replace("    u32 size;\n\n    out->t = -1;\n", "    u32 size;\n" + decl + "\n    out->t = -1;\n" + init)
    return b
G = "static inline SfdPts *PtsQ(SfdHn *hn, s32 idx) {\n    return &SFD_PTS(hn, idx);\n}\n\n"
REPL["w1"] = [(F0, viaq(F0, "    SfdPts *q;\n", "    q = &SFD_PTS(hn, idx);\n"))]
REPL["w2"] = [(F0, G + viaq(F0, "    SfdPts *q;\n", "    q = PtsQ(hn, idx);\n"))]
REPL["w3"] = [(F0, viaq(F0, "", "").replace("    SfdPtsRec *recs;\n", "    SfdPts *q = &SFD_PTS(hn, idx);\n    SfdPtsRec *recs;\n"))]
REPL["w4"] = [(F0, G + F0.replace("SFD_PTS(hn, idx).", "PtsQ(hn, idx)->"))]
