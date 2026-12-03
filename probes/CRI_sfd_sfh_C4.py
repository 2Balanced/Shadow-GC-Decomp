A = """    buf -= 6;
    len += 6;
    code = (buf[0] << 8) | buf[1];
    code <<= 8;
    code |= buf[2];
    code <<= 8;
    code |= buf[3];
    if (code != 0x1BF) {"""
SCORE = ["fn_803F11A4"]
DECL = ("    s32 code;\n    *out = 0;", "    s32 code;\n    u8 *p;\n    *out = 0;")
REPL = {}
def body(first):
    return "    buf -= 6;\n    len += 6;\n" + first + """    code <<= 8;
    code |= buf[2];
    code <<= 8;
    code |= buf[3];
    if (code != 0x1BF) {"""
REPL["sw"] = [(A, body("    code = buf[1] | (buf[0] << 8);\n"))]
REPL["sp"] = [(A, body("    code = buf[0] << 8;\n    code |= buf[1];\n"))]
REPL["q1"] = [DECL, (A, """    p = buf - 6;
    code = p[0] << 8;
    buf = p;
    len += 6;
    code |= buf[1];
    code <<= 8;
    code |= buf[2];
    code <<= 8;
    code |= buf[3];
    if (code != 0x1BF) {""")]
REPL["q2"] = [DECL, (A, """    p = buf - 6;
    len += 6;
    code = p[1] | (p[0] << 8);
    code <<= 8;
    code |= p[2];
    code <<= 8;
    code |= p[3];
    buf = p;
    if (code != 0x1BF) {""")]
REPL["q3"] = [DECL, (A, """    p = buf;
    buf -= 6;
    len += 6;
    code = buf[1] | (p[-6] << 8);
    code <<= 8;
    code |= buf[2];
    code <<= 8;
    code |= buf[3];
    if (code != 0x1BF) {""")]
REPL["q4"] = [(A, """    len += 6;
    code = (buf -= 6)[1] | (buf[0] << 8);
    code <<= 8;
    code |= buf[2];
    code <<= 8;
    code |= buf[3];
    if (code != 0x1BF) {""")]
REPL["r1"] = [DECL, (A, """    p = buf;
    buf = p - 6;
    len += 6;
    code = (buf[0] << 8) | buf[1];
    code <<= 8;
    code |= buf[2];
    code <<= 8;
    code |= buf[3];
    if (code != 0x1BF) {""")]
REPL["r2"] = [DECL, (A, """    p = buf;
    len += 6;
    buf = p - 6;
    code = (buf[0] << 8) | buf[1];
    code <<= 8;
    code |= buf[2];
    code <<= 8;
    code |= buf[3];
    if (code != 0x1BF) {""")]
REPL["r3"] = [(A, """    buf = (u8 *)(type = (s32)(buf - 6));
    len += 6;
    code = (buf[0] << 8) | buf[1];
    code <<= 8;
    code |= buf[2];
    code <<= 8;
    code |= buf[3];
    if (code != 0x1BF) {""")]
_P3 = """    p = buf - 6;
    len += 6;
    code = FIRST;
    code <<= 8;
    code |= p[2];
    code <<= 8;
    code |= p[3];
    if (code != 0x1BF) {
        code = (p[-2] << 8) | p[-1];
        code <<= 8;
        code |= p[0];
        code <<= 8;
        code |= p[1];
        p -= 2;
        len += 2;
        if (code != 0x1BF) {
            return 0;
        }
    }
    buf = p;"""
A2 = A + """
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
REPL["t0"] = [DECL, (A2, _P3.replace("FIRST", "(p[0] << 8) | p[1]"))]
REPL["t1"] = [DECL, (A2, _P3.replace("FIRST", "p[1] | (p[0] << 8)"))]
REPL["t2"] = [DECL, (A2, _P3.replace("FIRST", "p[0] << 8;\n    code |= p[1]"))]
NL = chr(10)
SIG = "s32 fn_803F11A4(SfdHdrHn *hn,"
END = ("    return 1;" + NL + "}" + NL + NL + "static inline", "    return 1;" + NL + "}" + NL + "#pragma PRAG reset" + NL + NL + "static inline")
for pr in ("opt_strength_reduction", "opt_lifetimes", "opt_loop_invariants", "opt_common_subs", "opt_dead_assignments", "opt_unroll_loops", "peephole"):
    REPL["pg_" + pr] = [(SIG, "#pragma %s off\n" % pr + SIG), (END[0], END[1].replace("PRAG", pr))]
INL = """static inline u8 *SfhBack(u8 *p, s32 n) {
    return p - n;
}

"""
REPL["in1"] = [(SIG, INL + SIG), (A, A.replace("    buf -= 6;", "    buf = SfhBack(buf, 6);"))]
REPL["in2"] = [(SIG, INL + SIG), (A2, A2.replace("    buf -= 6;", "    buf = SfhBack(buf, 6);").replace("        buf -= 2;", "        buf = SfhBack(buf, 2);"))]
REPL["am"] = [(A, A.replace("    buf -= 6;", "    buf = &buf[-6];"))]
REPL["am2"] = [(A, A.replace("    buf -= 6;", "    buf = -6 + buf;"))]
REPL["cp1"] = [DECL, (A, """    buf -= 6;
    len += 6;
    p = buf;
    code = (p[0] << 8) | p[1];
    code <<= 8;
    code |= p[2];
    code <<= 8;
    code |= p[3];
    if (code != 0x1BF) {""")]
REPL["cp2"] = [DECL, (A, """    p = buf -= 6;
    len += 6;
    code = (p[0] << 8) | p[1];
    code <<= 8;
    code |= p[2];
    code <<= 8;
    code |= p[3];
    if (code != 0x1BF) {""")]
REPL["cp3"] = [DECL, (A, """    buf -= 6;
    p = buf;
    len += 6;
    code = (*p << 8) | p[1];
    code <<= 8;
    code |= p[2];
    code <<= 8;
    code |= p[3];
    if (code != 0x1BF) {""")]
