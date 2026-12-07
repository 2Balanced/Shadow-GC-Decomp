NL = chr(10)
import os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "..", "src", "CRI", "sfd_mpv.c"), newline="").read().replace("\r\n", "\n")
a = src.index("void fn_803F87EC(SfdMpvPrm *prm, s32 *wk, s32 *bufs) {")
b = src.index(NL + "}" + NL, a) + 3
OLD = src[a:b]
H = "void fn_803F87EC(SfdMpvPrm *prm, s32 *wk, s32 *bufs) {" + NL
def inl(wp, ww, wb, prmarg):
    return ("""static inline void sfd_mpv_SetPrmX(SfdMpvPrm *d, SfdMpvPrm *s) {
%s    *d = *s;
    d->x10 = NULL;
    d->x20 = NULL;
}

static inline void sfd_mpv_SetWkX(void **d, s32 *s) {
%s    d[0] = (void *)((s[0] + 31) & ~31);
    d[1] = (void *)((s[1] + 31) & ~31);
}

static inline void sfd_mpv_SetBufsX(void **d, s32 *s, SfdMpvPrm *prm) {
    s32 i;
%s    for (i = 0; i < 16; i++, d++) {
        if (i < prm->nbuf) {
            *d = (void *)((s[i] + 31) & ~31);
        } else {
            *d = NULL;
        }
    }
}

""" % ("    d = (SfdMpvPrm *)d;\n" if wp else "", "    d = (void **)d;\n" if ww else "", "    d = (void **)d;\n" if wb else ""))
REPL = {}
for wp in (0, 1):
    for ww in (0, 1):
        for wb in (0, 1):
            for cp in ("a", "b"):
                body = H + "    SfdMpvLib *lib = &lbl_805CB5E8;\n"
                if cp == "a":
                    body += "    sfd_mpv_SetPrmX(&lib->prm, prm);\n"
                else:
                    body += "    lib->prm = *prm;\n    sfd_mpv_SetPrmX2(&lib->prm);\n"
                body += "    sfd_mpv_SetWkX(lib->wk, wk);\n    sfd_mpv_SetBufsX(lib->bufs, bufs, prm);\n}\n"
                extra = "" if cp == "a" else """static inline void sfd_mpv_SetPrmX2(SfdMpvPrm *d) {
%s    d->x10 = NULL;
    d->x20 = NULL;
}

""" % ("    d = (SfdMpvPrm *)d;\n" if wp else "")
                REPL["%d%d%d%s" % (wp, ww, wb, cp)] = [(OLD, inl(wp, ww, wb, 0) + extra + body)]
SCORE = ["fn_803F87EC"]
