NL = chr(10)
A = """    buf -= 6;
    len += 6;
    code = (buf[0] << 8) | buf[1];
    code <<= 8;
    code |= buf[2];
    code <<= 8;
    code |= buf[3];
    if (code != 0x1BF) {
        code = (buf[-2] << 8) | buf[-1];
        code <<= 8;
        code |= buf[0];
        code <<= 8;
        code |= buf[1];"""
SIG = "s32 fn_803F11A4(SfdHdrHn *hn,"
INL1 = """static inline s32 sfh_Rd32(u8 *p) {
    s32 c = (p[0] << 8) | p[1];
    c <<= 8;
    c |= p[2];
    c <<= 8;
    c |= p[3];
    return c;
}

"""
INL2 = """static inline s32 sfh_Rd32(u8 *p) {
    return (((((p[0] << 8) | p[1]) << 8) | p[2]) << 8) | p[3];
}

"""
B1 = """    buf -= 6;
    len += 6;
    code = sfh_Rd32(buf);
    if (code != 0x1BF) {
        code = sfh_Rd32(buf - 2);"""
B2 = """    buf -= 6;
    len += 6;
    code = sfh_Rd32(buf);
    if (code != 0x1BF) {
        code = sfh_Rd32(&buf[-2]);"""
REPL = {}
REPL["i1"] = [(SIG, INL1 + SIG), (A, B1)]
REPL["i2"] = [(SIG, INL2 + SIG), (A, B1)]
REPL["i1b"] = [(SIG, INL1 + SIG), (A, B2)]
REPL["i2b"] = [(SIG, INL2 + SIG), (A, B2)]
# macro reading via a pointer variable deref first
REPL["d1"] = [(A, A.replace("code = (buf[0] << 8) | buf[1];", "code = (*buf << 8) | buf[1];", 1))]
REPL["d2"] = [(A, A.replace("code = (buf[0] << 8) | buf[1];", "code = *buf;\n    code = (code << 8) | buf[1];", 1))]
REPL["d3"] = [(A, A.replace("    code = (buf[0] << 8) | buf[1];\n    code <<= 8;\n    code |= buf[2];\n    code <<= 8;\n    code |= buf[3];", "    code = (((((*buf << 8) | *(buf + 1)) << 8) | *(buf + 2)) << 8) | *(buf + 3);", 1))]
SCORE = ["fn_803F11A4"]
DECL = ("    s32 code;\n    *out = 0;", "    s32 code;\n    u8 *p;\n    *out = 0;")
REPL["pi1"] = [DECL, (A, """    buf -= 6;
    len += 6;
    p = buf;
    code = *p++;
    code = (code << 8) | *p++;
    code = (code << 8) | *p++;
    code = (code << 8) | *p++;
    if (code != 0x1BF) {
        code = (buf[-2] << 8) | buf[-1];
        code <<= 8;
        code |= buf[0];
        code <<= 8;
        code |= buf[1];""")]
REPL["pi2"] = [DECL, (A, """    buf -= 6;
    len += 6;
    p = buf;
    code = (*p++ << 8);
    code |= *p++;
    code <<= 8;
    code |= *p++;
    code <<= 8;
    code |= *p;
    if (code != 0x1BF) {
        code = (buf[-2] << 8) | buf[-1];
        code <<= 8;
        code |= buf[0];
        code <<= 8;
        code |= buf[1];""")]
REPL["s1"] = [(A, A.replace("    buf -= 6;\n    len += 6;\n", "    len += 6;\n    buf -= 6;\n", 1))]
REPL["s2"] = [(A, A.replace("    buf -= 6;\n    len += 6;\n    code = (buf[0] << 8) | buf[1];", "    code = (buf[-6] << 8) | buf[-5];\n    buf -= 6;\n    len += 6;", 1))]
