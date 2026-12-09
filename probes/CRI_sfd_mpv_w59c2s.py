# wave 59 C2: fn_803F770C under #pragma opt_propagation off (masked of registers it differs from
# retail by one mr: FIND1's n1 ternary keeps a copy). Kept copies under propagation off are the
# coordinator's lever for code's missing neighbours; here the n1/lim forms of the split search.
SCORE = ["fn_803F770C"]
A = "s32 fn_803F770C(SfdMpvHn *hn, s32 *len, s32 *pcode, s32 *more) {"
B = "s32 fn_803F7368(SfdSjInfo *si, u32 code, u8 *q) {"
PROP = [(A, "#pragma opt_propagation off\n" + A), (B, "#pragma opt_propagation reset\n" + B)]
_T = open("src/CRI/sfd_mpv.c", encoding="utf-8").read()
def mac(name):
    i = _T.index("#define %s(" % name)
    j = _T.index("\nfound:\n", i) + len("\nfound:\n") if "FIND" in name else _T.index("    }\n\n", i) + 6
    return _T[i:j]
S2 = mac("SFD_MPV_SPLIT2")
S3 = S2.replace("SFD_MPV_SPLIT2(", "SFD_MPV_SPLIT3(").replace("lim = n1 + n2 - 3;   ", "lim = n2 + n1 - 3;   ")
F2 = mac("SFD_MPV_FIND2")
F3 = F2.replace("SFD_MPV_FIND2(", "SFD_MPV_FIND3(").replace("SFD_MPV_SPLIT2(si", "SFD_MPV_SPLIT3(si")
DEF3 = S3 + "\n" + F3 + "\n"
ANCH = "#define SFD_MPV_FINDB("
F1 = "    SFD_MPV_FIND(si, 0xCE, tmp1, pos, code, t, n1, n2, lim, p, i, found1)"
REPL = {"p0": PROP,
        "p1": PROP + [(F1, F1.replace("SFD_MPV_FIND(", "SFD_MPV_FIND2("))],
        "p2": PROP + [(ANCH, DEF3 + ANCH), (F1, F1.replace("SFD_MPV_FIND(", "SFD_MPV_FIND3("))],
        }
