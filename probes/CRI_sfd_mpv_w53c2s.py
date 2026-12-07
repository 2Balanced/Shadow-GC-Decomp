import os
NL = chr(10)
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "..", "src", "CRI", "sfd_mpv.c"), newline="").read().replace("\r\n", "\n")
a = src.index("void fn_803F87EC(SfdMpvPrm *prm, s32 *wk, s32 *bufs) {")
b = src.index(NL + "}" + NL, a) + 3
OLD = src[a:b]
H = "void fn_803F87EC(SfdMpvPrm *prm, s32 *wk, s32 *bufs) {" + NL
G = ["s32 sfdmpv_x00;\n", "s32 sfdmpv_size;\n", "s32 sfdmpv_count;\n", "u8 *sfdmpv_buf;\n", "void *sfdmpv_bufs[16];\n", "void *sfdmpv_wk[2];\n", "SfdMpvPrm sfdmpv_prm;\n"]
BODY = H + """    s32 i;
    sfdmpv_prm = *prm;
    sfdmpv_prm.x10 = NULL;
    sfdmpv_prm.x20 = NULL;
    sfdmpv_wk[0] = (void *)((wk[0] + 31) & ~31);
    sfdmpv_wk[1] = (void *)((wk[1] + 31) & ~31);
    for (i = 0; i < 16; i++) {
        if (i < prm->nbuf) {
            sfdmpv_bufs[i] = (void *)((bufs[i] + 31) & ~31);
        } else {
            sfdmpv_bufs[i] = NULL;
        }
    }
}
"""
REPL = {}
for nm, g in [("fwd", G), ("rev", G[::-1])]:
    for st in ["", "static "]:
        REPL[nm + ("s" if st else "")] = [(OLD, "".join(st + x for x in g) + "\n" + BODY)]
SCORE = ["fn_803F87EC"]
