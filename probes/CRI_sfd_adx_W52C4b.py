SCORE = ["fn_803EE000"]
OLD = open("src/CRI/sfd_adx.c", encoding="utf-8").read().replace("\r\n", "\n")
ANCH = "void fn_803EE000(SfdAdxHn *hn, u8 *buf, s32 len, s32 *out) {\n"
_s = OLD.index(ANCH)
_e = OLD.index("\n}\n", _s) + 3
F0 = OLD[_s:_e]
W = ("    SfdAdxWork *work = hn->work;\n    *out = 0;\n", "    SfdAdxWork *work;\n    *out = 0;\n    work = hn->work;\n")
S0 = F0.index("        found = 0;\n        best = NULL;")
S1 = F0.index("        n = p - buf;\n")
SEARCH = F0[S0:S1]
def ded(t):
    return "\n".join(l[4:] if l.startswith("    ") else l for l in t.split("\n"))
INL = ("static inline u8 *SfdAdxFindHdr(SfdAdxHn *hn, u8 *buf, s32 len) {\n%s" + ded(SEARCH) + "    return p;\n}\n\n")
DECLS_ALL = "    u8 *p;\n    s32 found;\n    u8 *best;\n    u8 *bestp;\n    u8 *end;\n    u8 *q;\n    s32 pos2;\n"
F1 = F0.replace(SEARCH, "        p = SfdAdxFindHdr(hn, buf, len);\n")
F1 = F1.replace("    s32 found;\n    u8 *best;\n    u8 *bestp;\n    u8 *end;\n    u8 *q;\n", "").replace("    s32 pos2;\n", "")
REPL = {}
REPL["base"] = []
REPL["w"] = [W]
REPL["i1"] = [(F0, INL % DECLS_ALL + F1)]
REPL["i1w"] = [(F0, INL % DECLS_ALL + F1), W]
F2 = F1.replace("        p = SfdAdxFindHdr(hn, buf, len);\n        n = p - buf;\n", "        n = SfdAdxFindHdr(hn, buf, len) - buf;\n").replace("    u8 *p;\n", "")
REPL["i2w"] = [(F0, INL % DECLS_ALL + F2), W]
REPL["i3w"] = [(F0, INL % "    s32 pos2;\n    u8 *q;\n    u8 *end;\n    u8 *bestp;\n    u8 *best;\n    s32 found;\n    u8 *p;\n" + F2), W]
import itertools
D3 = "    s32 pos2;\n    u8 *q;\n    u8 *end;\n    u8 *bestp;\n    u8 *best;\n    s32 found;\n    u8 *p;\n"
SIG = "static inline u8 *SfdAdxFindHdr(SfdAdxHn *hn, u8 *buf, s32 len) {\n"
CALL = "SfdAdxFindHdr(hn, buf, len)"
names = {"hn": "SfdAdxHn *hn", "buf": "u8 *buf", "len": "s32 len"}
for perm in itertools.permutations(["hn", "buf", "len"]):
    k = "p_" + "".join(x[0] for x in perm)
    REPL[k] = [(F0, (INL % D3).replace(SIG, "static inline u8 *SfdAdxFindHdr(%s) {\n" % ", ".join(names[x] for x in perm)) + F2.replace(CALL, "SfdAdxFindHdr(%s)" % ", ".join(perm))), W]
# end passed instead of len
INLE = (INL % D3).replace(SIG, "static inline u8 *SfdAdxFindHdr(SfdAdxHn *hn, u8 *buf, u8 *end) {\n").replace("    u8 *end;\n", "").replace("        end = buf + len;\n", "")
REPL["e1"] = [(F0, INLE + F2.replace(CALL, "SfdAdxFindHdr(hn, buf, buf + len)")), W]
INLN = (INL % D3).replace("static inline u8 *SfdAdxFindHdr", "static inline s32 SfdAdxFindHdr").replace("    return p;\n}", "    return p - buf;\n}")
REPL["n1"] = [(F0, INLN + F2.replace("SfdAdxFindHdr(hn, buf, len) - buf", "SfdAdxFindHdr(hn, buf, len)")), W]
# the whole else chain in the inline
E0 = F2[F2.index("    } else if (fn_803F0924(hn) >= 108) {"):F2.index("    work->read = fn_803EE174;")]
REPL["n2"] = [(F0, INLN.replace("    s32 pos2;\n", "    s32 pos2;\n    if (fn_803F0924(hn) >= 108) {\n        return 0;\n    }\n", 1) + F2.replace("SfdAdxFindHdr(hn, buf, len) - buf", "SfdAdxFindHdr(hn, buf, len)").replace(E0, "    } else {\n        n = SfdAdxFindHdr(hn, buf, len);\n    }\n")), W]
