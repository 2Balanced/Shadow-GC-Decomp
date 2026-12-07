"""wave 53 (C2): lbl_805CB5E8 as seven separate globals, declared in reverse address order."""
NL = chr(10)
GDECL = """u8 lbl_805CB664[0x12024];
SfdMpvLib lbl_805CB5E8;
"""
GNEW = """u8 lbl_805CB664[0x12024];
SfdMpvPrm lbl_805CB640;
void *lbl_805CB638[2];
void *lbl_805CB5F8[16];
u8 *lbl_805CB5F4;
s32 lbl_805CB5F0;
s32 lbl_805CB5EC;
s32 lbl_805CB5E8;
"""
P = [(GDECL, GNEW)]
# fn_803F87EC
P.append(("""    SfdMpvLib *lib = &lbl_805CB5E8;
    s32 i;
    lib->prm = *prm;
    lib->prm.x10 = NULL;
    lib->prm.x20 = NULL;
    lib->wk[0] = (void *)((wk[0] + 31) & ~31);
    lib->wk[1] = (void *)((wk[1] + 31) & ~31);
    for (i = 0; i < 16; i++) {
        if (i < prm->nbuf) {
            lib->bufs[i] = (void *)((bufs[i] + 31) & ~31);
        } else {
            lib->bufs[i] = NULL;
        }""", """    s32 i;
    lbl_805CB640 = *prm;
    lbl_805CB640.x10 = NULL;
    lbl_805CB640.x20 = NULL;
    lbl_805CB638[0] = (void *)((wk[0] + 31) & ~31);
    lbl_805CB638[1] = (void *)((wk[1] + 31) & ~31);
    for (i = 0; i < 16; i++) {
        if (i < prm->nbuf) {
            lbl_805CB5F8[i] = (void *)((bufs[i] + 31) & ~31);
        } else {
            lbl_805CB5F8[i] = NULL;
        }"""))
# fn_803F8348
P.append(("""s32 fn_803F8348(void) {
    SfdMpvLib *lib = &lbl_805CB5E8;
    s32 err;""", """s32 fn_803F8348(void) {
    s32 err;"""))
P.append(("""    memset(&lib->prm, 0, sizeof(lib->prm));
    memset(lib->wk, 0, sizeof(lib->wk));
    memset(lib->bufs, 0, sizeof(lib->bufs));
    lib->x00 = 0;""", """    memset(&lbl_805CB640, 0, sizeof(lbl_805CB640));
    memset(lbl_805CB638, 0, sizeof(lbl_805CB638));
    memset(lbl_805CB5F8, 0, sizeof(lbl_805CB5F8));
    lbl_805CB5E8 = 0;"""))
# fn_803F4084
P.append(("""s32 fn_803F4084(SfdMpvHn *hn) {
    SfdMpvLib *lib = &lbl_805CB5E8;
""", """s32 fn_803F4084(SfdMpvHn *hn) {
"""))
P.append(("SfdMpvSetBufLib(hn, lib->buf, lib->count, lib->size);", "SfdMpvSetBufLib(hn, lbl_805CB5F4, lbl_805CB5F0, lbl_805CB5EC);"))
# SfdMpvChkPrm
P.append(("lbl_805CB5E8.wk[0] == NULL", "lbl_805CB638[0] == NULL"))
P.append(("lbl_805CB5E8.wk[1] == NULL", "lbl_805CB638[1] == NULL"))
P.append(("lbl_805CB5E8.bufs[i] == NULL", "lbl_805CB5F8[i] == NULL"))
# fn_803F3CF4
P.append(("""s32 fn_803F3CF4(SfdMpvHn *hn, SfdMpvWork *w) {
    SfdMpvLib *lib = &lbl_805CB5E8;
""", """s32 fn_803F3CF4(SfdMpvHn *hn, SfdMpvWork *w) {
"""))
P.append(("""    if (SfdMpvChkPrm(&lib->prm) != 0) {""", """    if (SfdMpvChkPrm(&lbl_805CB640) != 0) {"""))
P.append(("""    w->prm = lib->prm;
    memcpy(w->wk, lib->wk, sizeof(w->wk));
    memcpy(w->buf, lib->bufs, sizeof(w->buf));""", """    w->prm = lbl_805CB640;
    memcpy(w->wk, lbl_805CB638, sizeof(w->wk));
    memcpy(w->buf, lbl_805CB5F8, sizeof(w->buf));"""))
# fn_803F3BA0
P.append(("""    void *mpv;
    SfdMpvLib *lib = &lbl_805CB5E8;
    SfdMpvWork *w = hn->work;""", """    void *mpv;
    SfdMpvWork *w = hn->work;"""))
P.append(("""    lib->prm = w->prm;
    memcpy(lib->wk, w->wk, sizeof(lib->wk));
    memcpy(lib->bufs, w->buf, sizeof(lib->bufs));
    lib->buf = w->bufs.buf;
    lib->count = w->bufs.count;
    lib->size = w->bufs.size;""", """    lbl_805CB640 = w->prm;
    memcpy(lbl_805CB638, w->wk, sizeof(lbl_805CB638));
    memcpy(lbl_805CB5F8, w->buf, sizeof(lbl_805CB5F8));
    lbl_805CB5F4 = w->bufs.buf;
    lbl_805CB5F0 = w->bufs.count;
    lbl_805CB5EC = w->bufs.size;"""))
REPL = {"glob": P, "base": []}
SCORE = ["fn_803F87EC", "fn_803F8348", "fn_803F4084", "fn_803F3CF4", "fn_803F3BA0"]
