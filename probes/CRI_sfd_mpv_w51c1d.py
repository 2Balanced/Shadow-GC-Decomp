SCORE = ["fn_803F7368"]
_src = open("src/CRI/sfd_mpv.c").read().split("\n")
_i = [k for k, l in enumerate(_src) if l.startswith("    p = tmp;")][0]
OLD = "\n".join(_src[_i:_i + 3]) + "\n"
NL = " " + chr(92) + "\n"
IDX = [(OLD, "".join(l + NL for l in ("    for (i = 0; i < lim; i++) {", "        if ((code = fn_803D7224(&tmp[i])) & (mask)) {")))]
C8 = """    case 8:
        if (code & 0x40) {
            SFD_MPV_FIND(*si, 8, tmp3, pos, c, t, n1, n2, lim, p, i, found3)
            if (pos == NULL || pos == q) {
                return 1;
            }
        }
        break;
"""
C4 = """    case 4:
        if (code & 0x48) {
            SFD_MPV_FIND(*si, 4, tmp4, pos, c, t, n1, n2, lim, p, i, found4)
            if (pos == NULL || pos == q) {
                return 1;
            }
        }
        break;
"""
DECL = """    s32 k;
    u32 c;
    u32 t;
    u8 *pos;
    s32 n1;
    s32 n2;
    s32 lim;
    u8 *p;
    s32 i;
"""
REPL = {
    "swap": IDX + [(C8 + C4, C4 + C8)],
}
import itertools
names = ["s32 k;", "u32 c;", "u8 *pos;", "s32 n1;", "s32 n2;", "s32 lim;", "s32 i;"]
n = 0
for perm in itertools.permutations(names):
    if perm.index("s32 k;") != 0:
        continue
    d = "".join("    %s\n" % x for x in perm) + "    u32 t;\n    u8 *p;\n"
    REPL["o%03d" % n] = IDX + [(DECL, d)]
    n += 1
