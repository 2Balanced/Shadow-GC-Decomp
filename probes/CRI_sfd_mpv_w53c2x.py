import os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "..", "src", "CRI", "sfd_mpv.c"), newline="").read().replace("\r\n", "\n")
SCORE = ["fn_803F7368", "fn_803F42F4", "fn_803F770C"]
import re
MAC = re.search("    p = tmp; +" + chr(92) * 2 + chr(10), src).group(0)
assert MAC in src, "mac"
P42 = "        p = tmp;" + chr(10)
ANCH = "/* Finds the next start code whose type bit is in mask"
INL = {
 "z0": """static inline u8 *SfdMpvTmpX(u8 *t) {
    if (0) {
        return NULL;
    }
    return t;
}

""",
 "z1": """static inline u8 *SfdMpvTmpX(u8 *t) {
    if (t == NULL) {
        return NULL;
    }
    return t;
}

""",
 "z2": """static inline u8 *SfdMpvTmpX(u8 *t) {
    u8 *r = t;
    return r;
}

""",
}
REPL = {}
for k, inl in INL.items():
    for where in ["m", "f", "mf"]:
        r = [(ANCH, inl + ANCH)]
        if "m" in where:
            r.append((MAC, MAC.replace("p = tmp;" + " " * 12, "p = SfdMpvTmpX(tmp);")))
        if "f" in where:
            r.append((P42, "        p = SfdMpvTmpX(tmp);\n"))
        REPL[k + where] = r
