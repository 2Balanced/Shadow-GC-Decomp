SCORE = ["fn_803EE000"]
T = """    if (found != 0) {
        if (bestp == NULL) {
            fn_803F1478(hn, 0xFF000C0A);
            p = buf;
        } else {
            p = bestp;
        }
    }
    return p;
}
"""
REPL = {"base": []}
REPL["r2"] = [(T, """    if (found != 0) {
        if (bestp == NULL) {
            fn_803F1478(hn, 0xFF000C0A);
            return buf;
        }
        return bestp;
    }
    return p;
}
""")]
REPL["r1"] = [(T, """    res = p;
    if (found != 0) {
        if (bestp == NULL) {
            fn_803F1478(hn, 0xFF000C0A);
            res = buf;
        } else {
            res = bestp;
        }
    }
    return res;
}
"""), ("    s32 found;\n    u8 *p;\n", "    s32 found;\n    u8 *p;\n    u8 *res;\n")]
REPL["r1b"] = [REPL["r1"][0], ("    s32 pos2;\n", "    u8 *res;\n    s32 pos2;\n")]
REPL["r3"] = [(T, """    if (found != 0) {
        if (bestp == NULL) {
            fn_803F1478(hn, 0xFF000C0A);
            p = SfdAdxR2(buf);
        } else {
            p = bestp;
        }
    }
    return p;
}
"""), ("static inline u8 *SfdAdxFindHdr(", "static inline u8 *SfdAdxR2(u8 *r) {\n    return r;\n}\n\nstatic inline u8 *SfdAdxFindHdr(")]
REPL["r4"] = [(T, """    if (found != 0) {
        if (bestp == NULL) {
            fn_803F1478(hn, 0xFF000C0A);
            p = buf;
        } else {
            p = SfdAdxR2(bestp);
        }
    }
    return SfdAdxR2(p);
}
"""), ("static inline u8 *SfdAdxFindHdr(", "static inline u8 *SfdAdxR2(u8 *r) {\n    return r;\n}\n\nstatic inline u8 *SfdAdxFindHdr(")]
REPL["r5"] = [("        n = SfdAdxFindHdr(hn, buf, len) - buf;", "        q = SfdAdxFindHdr(hn, buf, len);\n        n = q - buf;"), ("    SfdAdxWork *work;\n    *out = 0;", "    SfdAdxWork *work;\n    u8 *q;\n    *out = 0;")]
REPL["r6"] = [("        n = SfdAdxFindHdr(hn, buf, len) - buf;", "        q = SfdAdxFindHdr(hn, buf, len);\n        n = q - buf;"), ("    s32 n;\n", "    u8 *q;\n    s32 n;\n")]
