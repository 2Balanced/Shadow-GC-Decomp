SCORE = ["fn_803EE000"]
src = open("src/CRI/sfd_adx.c", encoding="utf-8").read().replace("\r\n", "\n")
i0 = src.index("static inline u8 *SfdAdxFindHdr(")
i1 = src.index("\n}\n", i0) + 3
F = src[i0:i1]
G = F.replace("static inline u8 *SfdAdxFindHdr(SfdAdxHn *hn, u8 *buf, s32 len) {", "static inline void SfdAdxFindHdr(SfdAdxHn *hn, u8 *buf, s32 len, u8 **pp) {")
G = G.replace("    u8 *p;\n", "").replace("    found = 0;\n", "    hn = (SfdAdxHn *)hn;\n    found = 0;\n", 1)
G = G.replace("    return p;\n", "")
import re
G = re.sub(r"\bp\b", "*pp", G)
G = G.replace("u8 **pp", "u8 **pp")
C0 = "        n = SfdAdxFindHdr(hn, buf, len) - buf;"
C1 = "        SfdAdxFindHdr(hn, buf, len, &p);\n        n = p - buf;"
REPL = {"base": []}
for dn, (a, b) in {"d0": ("    s32 n;\n", "    s32 n;\n    u8 *p;\n"), "d1": ("    s32 n;\n", "    u8 *p;\n    s32 n;\n"), "d2": ("    SfdAdxWork *work;\n    *out = 0;", "    SfdAdxWork *work;\n    u8 *p;\n    *out = 0;")}.items():
    REPL[dn] = [(F, G), (C0, C1), (a, b)]
print(G)
