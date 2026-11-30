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
        code |= buf[1];
        buf -= 2;
        len += 2;
        if (code != 0x1BF) {
            return 0;
        }
    }"""
F = "s32 fn_803F11A4(SfdHdrHn *hn,"
RD = """static inline s32 SfdRd32(u8 *p) {
    s32 code;
    code = (p[0] << 8) | p[1];
    code <<= 8;
    code |= p[2];
    code <<= 8;
    code |= p[3];
    return code;
}

"""
RD2 = """static inline s32 SfdRd32(u8 *p) {
    return (((((p[0] << 8) | p[1]) << 8) | p[2]) << 8) | p[3];
}

"""
SCORE = ["fn_803F11A4"]
def mk(rd, body):
    return [(F, rd + F), (A, body)]
B1 = """    buf -= 6;
    len += 6;
    if (SfdRd32(buf) != 0x1BF) {
        buf -= 2;
        len += 2;
        if (SfdRd32(buf) != 0x1BF) {
            return 0;
        }
    }"""
B2 = """    buf -= 6;
    len += 6;
    if (SfdRd32(buf) != 0x1BF) {
        if (SfdRd32(buf - 2) != 0x1BF) {
            return 0;
        }
        buf -= 2;
        len += 2;
    }"""
B3 = """    buf -= 6;
    len += 6;
    code = SfdRd32(buf);
    if (code != 0x1BF) {
        code = SfdRd32(buf - 2);
        buf -= 2;
        len += 2;
        if (code != 0x1BF) {
            return 0;
        }
    }"""
REPL = {}
for i, b in enumerate([B1, B2, B3]):
    REPL["rd_%d" % i] = mk(RD, b)
    REPL["rd2_%d" % i] = mk(RD2, b)
