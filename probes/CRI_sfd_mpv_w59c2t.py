# wave 59 C2: fn_803F770C under #pragma opt_propagation off, FIND1's n1 forms that load c1.len
# straight into n1 (under propagation off the ternary keeps its load in r0 plus an mr).
SCORE = ["fn_803F770C"]
A = "s32 fn_803F770C(SfdMpvHn *hn, s32 *len, s32 *pcode, s32 *more) {"
B = "s32 fn_803F7368(SfdSjInfo *si, u32 code, u8 *q) {"
PROP = [(A, "#pragma opt_propagation off\n" + A), (B, "#pragma opt_propagation reset\n" + B)]
_T = open("src/CRI/sfd_mpv.c", encoding="utf-8").read()
def mac(name):
    i = _T.index("#define %s(" % name)
    j = _T.index("\nfound:\n", i) + len("\nfound:\n") if "FIND" in name else _T.index("    }\n\n", i) + 6
    return _T[i:j]
S1 = mac("SFD_MPV_SPLIT")
F1M = mac("SFD_MPV_FIND")
N1 = [l for l in S1.splitlines(True) if l.startswith("    n1 = ((si).c1.len < 3)")][0]
assert N1 in S1
def bs(lines):
    return "".join("%-97s" % l + chr(92) + chr(10) for l in lines)
FORMS = {
    "f1": ["    n1 = (si).c1.len;", "    n1 = (n1 < 3) ? n1 : 3;"],
    "f2": ["    n1 = (si).c1.len;", "    if (n1 >= 3) {", "        n1 = 3;", "    }"],
    "f3": ["    n1 = (si).c1.len;", "    if (n1 < 3) {", "    } else {", "        n1 = 3;", "    }"],
    "f4": ["    if ((n1 = (si).c1.len) >= 3) {", "        n1 = 3;", "    }"],
    "f5": ["    n1 = ((n1 = (si).c1.len) < 3) ? n1 : 3;"],
    "f6": ["    if ((si).c1.len < 3) {", "        n1 = (si).c1.len;", "    } else {", "        n1 = 3;", "    }"],
}
ANCH = "#define SFD_MPV_FINDB("
F1 = "    SFD_MPV_FIND(si, 0xCE, tmp1, pos, code, t, n1, n2, lim, p, i, found1)"
REPL = {"p0": PROP}
for k, lines in FORMS.items():
    sx = S1.replace("SFD_MPV_SPLIT(", "SFD_MPV_SPLITX(").replace(N1, bs(lines))
    fx = F1M.replace("SFD_MPV_FIND(", "SFD_MPV_FINDX(").replace("SFD_MPV_SPLIT(si", "SFD_MPV_SPLITX(si")
    REPL[k] = PROP + [(ANCH, sx + "\n" + fx + "\n" + ANCH), (F1, F1.replace("SFD_MPV_FIND(", "SFD_MPV_FINDX("))]
