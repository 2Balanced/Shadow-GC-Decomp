SCORE = ["fn_803F7368"]
OLD_CASES = """    case 8:
        if (code & 0x40) {
            SFD_MPV_FIND(*si, 8, tmp3, pos, c, t, n1, n2, lim, p, i, found3)
            if (pos == NULL || pos == q) {
                return 1;
            }
        }
        break;
    case 4:
        if (code & 0x48) {
            SFD_MPV_FIND(*si, 4, tmp4, pos, c, t, n1, n2, lim, p, i, found4)
            if (pos == NULL || pos == q) {
                return 1;
            }
        }
        break;"""
OLD_DECL = """    u8 buf[4];
    u8 tmp3[8];
    u8 tmp4[8];
    s32 k;
    u32 c;
    u32 t;
    u8 *pos;
    s32 n1;
    s32 n2;
    s32 lim;
    u8 *p;
    s32 i;
    if (q == NULL) {"""
ANCH = "s32 fn_803F7368(SfdSjInfo *si, u32 code, u8 *q) {\n"
def inl(variant):
    if variant == "ptr":
        sig = "static inline u8 *SfdMpvFindX(SfdSjInfo *si, u32 mask, u32 *code) {\n"
        setc = "*code = "
    else:
        sig = "static inline u8 *SfdMpvFindX(SfdSjInfo *si, u32 mask) {\n"
        setc = ""
    return sig + """    u8 tmp[8];
    u8 *pos;
    s32 n1;
    s32 n2;
    s32 lim;
    u8 *p;
    s32 i;
    pos = fn_803D7038(si->c1.data, si->c1.len, mask);
    if (pos != NULL) {
        %sfn_803D7224(pos);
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
            if ((%sfn_803D7224(p)) & mask) {
                return si->c1.data + si->c1.len - n1 + i;
            }
        }
        pos = fn_803D7038(si->c2.data, si->c2.len, mask);
        if (pos != NULL) {
            %sfn_803D7224(pos);
        } else {
            pos = NULL;
        }
    }
    return pos;
}
""" % (setc, setc, setc)
REPL = {}
for v in ("ptr", "noptr"):
    arg = ", &c" if v == "ptr" else ""
    cases = """    case 8:
        if (code & 0x40) {
            pos = SfdMpvFindX(si, 8%s);
            if (pos == NULL || pos == q) {
                return 1;
            }
        }
        break;
    case 4:
        if (code & 0x48) {
            pos = SfdMpvFindX(si, 4%s);
            if (pos == NULL || pos == q) {
                return 1;
            }
        }
        break;""" % (arg, arg)
    decl = """    u8 buf[4];
    s32 k;
    u32 c;
    u8 *pos;
    if (q == NULL) {"""
    REPL[v] = [(ANCH, inl(v) + ANCH), (OLD_CASES, cases), (OLD_DECL, decl)]
