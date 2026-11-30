O = "static inline int sfx_ChkWorkSize(int wsize) {\n    return wsize >= 0x301F;\n}"
CHK = [(O, "static int sfx_ChkWorkSize(int wsize) {\n    if (wsize >= 0x301F) {\n        return 1;\n    }\n    return 0;\n}")]
D = """    SfxAHn *ahn;
    if (hn == 0) {
        return;
    }
    ahn = hn->ahn;
    hn->used = 0;
    fn_803D26EC(hn->zhn);
    fn_803D1544(ahn);"""
REPL = {
    "base": CHK,
    "two": CHK + [(D, """    void *zhn;
    SfxAHn *ahn;
    if (hn == 0) {
        return;
    }
    zhn = hn->zhn;
    ahn = hn->ahn;
    hn->used = 0;
    fn_803D26EC(zhn);
    fn_803D1544(ahn);""")],
    "two2": CHK + [(D, """    void *zhn;
    SfxAHn *ahn;
    if (hn == 0) {
        return;
    }
    hn->used = 0;
    zhn = hn->zhn;
    ahn = hn->ahn;
    fn_803D26EC(zhn);
    fn_803D1544(ahn);""")],
    "two3": CHK + [(D, """    SfxAHn *ahn;
    void *zhn;
    if (hn == 0) {
        return;
    }
    zhn = hn->zhn;
    ahn = hn->ahn;
    hn->used = 0;
    fn_803D26EC(zhn);
    fn_803D1544(ahn);""")],
    "one": CHK + [(D, """    SfxAHn *ahn;
    if (hn == 0) {
        return;
    }
    hn->used = 0;
    ahn = hn->ahn;
    fn_803D26EC(hn->zhn);
    fn_803D1544(ahn);""")],
}
SCORE = ["fn_803D10F8", "fn_803D1098"]
