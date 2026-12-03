import itertools
SCORE = ["fn_803F7368"]
exec(open("probes/CRI_sfd_mpv_w51c1a.py").read().split("ANCH =")[0])
REPL = {}
VARS = ["u32 t;", "u8 *pos;", "s32 n1;", "s32 n2;", "s32 lim;", "u8 *p;", "s32 i;"]
def cases(d8, d4, outerpos):
    pd = "" if outerpos else "            u8 *pos;\n"
    return """    case 8:
        if (code & 0x40) {
            u8 tmp3[8];
%s            SFD_MPV_FIND(*si, 8, tmp3, pos, c, t, n1, n2, lim, p, i, found3)
            if (pos == NULL || pos == q) {
                return 1;
            }
        }
        break;
    case 4:
        if (code & 0x48) {
            u8 tmp4[8];
%s            SFD_MPV_FIND(*si, 4, tmp4, pos, c, t, n1, n2, lim, p, i, found4)
            if (pos == NULL || pos == q) {
                return 1;
            }
        }
        break;""" % (d8, d4)
def decl(vs):
    return "".join("            %s\n" % v for v in vs)
base = [v for v in VARS if v != "u8 *pos;"]
for name, d, outer in [("a", VARS, False), ("b", base, True)]:
    if outer:
        od = "    u8 buf[4];\n    s32 k;\n    u32 c;\n    u8 *pos;\n    if (q == NULL) {"
    else:
        od = "    u8 buf[4];\n    s32 k;\n    u32 c;\n    if (q == NULL) {"
    REPL[name] = [(OLD_CASES, cases(decl(d), decl(d), outer)), (OLD_DECL, od)]
