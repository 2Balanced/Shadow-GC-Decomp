"""ready-only readers (sfh_info.c, wave 46 c7)."""
OLD = """s32 fn_804012B0(SfhInfo *sh, s32 *out) {
    SfhData *data;

    *out = 0;
    data = sh->data;"""
ALTS = {"r": (OLD, [
"""static inline SfhData *SfhGetData(SfhInfo *sh) {
    return sh->data;
}

s32 fn_804012B0(SfhInfo *sh, s32 *out) {
    SfhData *data;

    *out = 0;
    data = SfhGetData(sh);""",
"""static inline SfhData *SfhGetData(SfhInfo *sh) {
    SfhData *data = sh->data;
    return data;
}

s32 fn_804012B0(SfhInfo *sh, s32 *out) {
    SfhData *data;

    *out = 0;
    data = SfhGetData(sh);""",
"""s32 fn_804012B0(SfhInfo *sh, s32 *out) {
    SfhData *data;
    s32 zero = 0;

    *out = zero;
    data = sh->data;""",
])}
