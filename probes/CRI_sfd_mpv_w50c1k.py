SCORE = ["fn_803F7368"]
REPL = {}
DECL = """    s32 k;
    u32 c;
    u32 t;
    u8 *pos;
    s32 n1;
    s32 n2;
    s32 lim;
    u8 *p;
    s32 i;
    if (q == NULL) {
        return 1;
    }
    if (q == si->c1.data) {"""
C8 = "            SFD_MPV_FIND(*si, 8, tmp3, pos, c, t, n1, n2, lim, p, i, found3)\n"
C4 = "            SFD_MPV_FIND(*si, 4, tmp4, pos, c, t, n1, n2, lim, p, i, found4)\n"
def inl(order, tmpparam, name="SfdMpvFindSj"):
    decl = {"code": "    u32 code;\n", "n1": "    s32 n1;\n", "n2": "    s32 n2;\n", "lim": "    s32 lim;\n", "p": "    u8 *p;\n", "i": "    s32 i;\n", "pos": "    u8 *pos;\n", "tmp": "    u8 tmp[8];\n"}
    params = "SfdSjInfo *si, u32 mask" + (", u8 *tmp" if tmpparam else "")
    body = "".join(decl[o] for o in order if not (o == "tmp" and tmpparam))
    body += """    pos = fn_803D7038(si->c1.data, si->c1.len, mask);
    if (pos != NULL) {
        code = fn_803D7224(pos);
    } else if (si->c2.len == 0) {
        pos = NULL;
    } else {
        n1 = (si->c1.len < 3) ? si->c1.len : 3;
        n2 = (si->c2.len < 3) ? si->c2.len : 3;
        memcpy(tmp, si->c1.data + si->c1.len - n1, n1);
        memcpy(tmp + n1, si->c2.data, n2);
        lim = n1 + n2 - 3;
        p = tmp;
        for (i = 0; i < lim; i++, p++) {
            if ((code = fn_803D7224(p)) & mask) {
                return si->c1.data + si->c1.len - n1 + i;
            }
        }
        pos = fn_803D7038(si->c2.data, si->c2.len, mask);
        if (pos != NULL) {
            code = fn_803D7224(pos);
        } else {
            pos = NULL;
        }
    }
    return pos;
}

"""
    return "static inline u8 *" + name + "(" + params + ") {\n" + body
ANCH = "s32 fn_803F7368(SfdSjInfo *si, u32 code, u8 *q) {\n"
ORD = {"o1": ["code", "n1", "n2", "lim", "p", "i", "pos", "tmp"], "o2": ["pos", "code", "n1", "n2", "lim", "p", "i", "tmp"], "o3": ["i", "p", "lim", "n2", "n1", "code", "pos", "tmp"], "o4": ["tmp", "pos", "code", "n1", "n2", "lim", "p", "i"]}
for k, o in ORD.items():
    for tp in (0, 1):
        nm = k + ("t" if tp else "")
        REPL[nm] = [(ANCH, inl(o, tp) + ANCH), (C8, "            pos = SfdMpvFindSj(si, 8" + (", tmp3" if tp else "") + ");\n"), (C4, "            pos = SfdMpvFindSj(si, 4" + (", tmp4" if tp else "") + ");\n")]
        if not tp:
            REPL[nm].append(("    u8 tmp3[8];\n    u8 tmp4[8];\n", ""))
