SRC = open("src/CRI/sfd_pts.c", newline="").read().replace("\r\n", "\n")
i = SRC.index("s32 fn_803FB4C0(SfdHn *hn")
j = SRC.index("\n}\n", i) + 3
OLD = SRC[i:j]
SCORE = ["fn_803FB4C0"]
Q1 = """s32 fn_803FB4C0(SfdHn *hn, s32 idx, u32 pos, SfdPtsRec *out) {
    SfdPts *q;
    SfdPtsRec *recs;
    u32 base;
    u32 size;
    u32 end;
    s32 rd;
    s32 cap;
    s32 k;
    s32 found;

    q = &hn->pts[idx];
    out->t = -1;
    recs = q->buf;
    base = q->f_00;
    size = q->f_04;
    if (recs == NULL) {
        return 0;
    }
    end = base + size;
    if (pos >= end) {
        pos -= size;
    }
    if (q->f_28 != 0) {
        rd = q->f_30;
        cap = q->f_24;
        found = PtsFind(recs, rd, q->f_28, cap, pos, base, size, end);
        if (found != -1) {
            k = (rd + found < cap) ? rd + found : rd + found - cap;
            q->f_28 -= found;
            q->f_30 = k;
            *out = q->buf[k];
        }
    }
    return 0;
}
"""
REPL = {"q1": [(OLD, Q1)]}
REPL["q2"] = [(OLD, Q1.replace("    q = &hn->pts[idx];\n    out->t = -1;\n", "    out->t = -1;\n    q = &hn->pts[idx];\n"))]
REPL["q3"] = [(OLD, Q1.replace("    SfdPts *q;\n", "").replace("    SfdPtsRec *out) {\n", "").replace("    q = &hn->pts[idx];\n", "").replace("s32 fn_803FB4C0(SfdHn *hn, s32 idx, u32 pos, SfdPtsRec *out) {\n", "s32 fn_803FB4C0(SfdHn *hn, s32 idx, u32 pos, SfdPtsRec *out) {\n    SfdPts *q = &hn->pts[idx];\n"))]
for k in list(REPL):
    REPL[k + "c"] = REPL[k] + [("s32 fn_803FB4C0(SfdHn *hn, s32 idx", "#pragma opt_common_subs off\ns32 fn_803FB4C0(SfdHn *hn, s32 idx"), ("            *out = q->buf[k];\n        }\n    }\n    return 0;\n}\n", "            *out = q->buf[k];\n        }\n    }\n    return 0;\n}\n#pragma opt_common_subs reset\n")]
def rv(name, *pairs):
    s = OLD
    for a, b in pairs:
        assert a in s, (name, a)
        s = s.replace(a, b)
    REPL[name] = [(OLD, s)]
rv("n1", ("    s32 found;\n", "    s32 found;\n    s32 n;\n"), ("    if (hn->pts[idx].f_28 != 0) {\n", "    n = hn->pts[idx].f_28;\n    if (n != 0) {\n"), ("hn->pts[idx].f_28, cap, pos", "n, cap, pos"))
rv("t1", ("    if (pos >= end) {\n        pos -= size;\n    }\n", "    pos = (pos >= end) ? pos - size : pos;\n"))
rv("t2", ("    if (pos >= end) {\n        pos -= size;\n    }\n", "    if (pos >= end) {\n        pos = pos - size;\n    }\n"))
rv("r1", ("            *out = hn->pts[idx].buf[k];", "            *out = recs[k];"))
rv("o1", ("    out->t = -1;\n    recs", "    recs"), ("    if (recs == NULL) {", "    out->t = -1;\n    if (recs == NULL) {"))
rv("e1", ("    if (recs == NULL) {\n        return 0;\n    }\n", "    if (recs != NULL) {\n"), ("            *out = hn->pts[idx].buf[k];\n        }\n    }\n    return 0;", "            *out = hn->pts[idx].buf[k];\n        }\n    }\n    }\n    return 0;"))
NL = chr(10)
H1 = OLD.replace("hn->pts[idx].", "h->pts[0].").replace("    s32 found;" + NL, "    s32 found;" + NL + "    SfdHn *h;" + NL, 1).replace("    out->t = -1;" + NL, "    h = (SfdHn *)((u8 *)hn + idx * sizeof(SfdPts));" + NL + "    out->t = -1;" + NL, 1)
REPL["h1"] = [(OLD, H1)]
H2 = H1.replace("    h = (SfdHn *)((u8 *)hn + idx * sizeof(SfdPts));" + NL + "    out->t = -1;" + NL, "    out->t = -1;" + NL + "    h = (SfdHn *)((u8 *)hn + idx * sizeof(SfdPts));" + NL)
REPL["h2"] = [(OLD, H2)]
INL = ("static inline s32 PtsFind", "static inline SfdHn *PtsBase(SfdHn *hn, s32 idx) {" + NL + "    return (SfdHn *)((u8 *)hn + idx * sizeof(SfdPts));" + NL + "}" + NL + NL + "static inline s32 PtsFind")
REPL["h3"] = [INL, (OLD, H1.replace("(SfdHn *)((u8 *)hn + idx * sizeof(SfdPts))", "PtsBase(hn, idx)"))]
REPL["h4"] = [INL, (OLD, H2.replace("(SfdHn *)((u8 *)hn + idx * sizeof(SfdPts))", "PtsBase(hn, idx)"))]
H5 = OLD.replace("hn->pts[idx].", "PtsBase(hn, idx)->pts[0].")
REPL["h5"] = [INL, (OLD, H5)]
H6 = OLD.replace("hn->pts[idx].", "((SfdHn *)((u8 *)hn + idx * sizeof(SfdPts)))->pts[0].")
REPL["h6"] = [(OLD, H6)]
