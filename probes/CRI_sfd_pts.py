"""fn_803FBE08 shapes (sfd_pts.c, wave 46 c7)."""
ALTS = {}
ALTS["a"] = ("    TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);", [
    "    TimeInfoUpdate(hn, hn->tinfo, SfdHnTm(hn));",
])
ALTS["b"] = ("            t = hn->stm[hn->pts[hn->stm[0].f_14].f_38].f_20;", [
    "            t = SfdHnStm(hn)[hn->pts[hn->stm[0].f_14].f_38].f_20;",
    "            stm = SfdHnStm(hn);\n            t = stm[hn->pts[stm[0].f_14].f_38].f_20;",
])
ALTS["c"] = ("    s32 t;\n\n    if (fn_803F0864(hn) != 0) {", ["    s32 t;\n    SfdStm *stm;\n\n    if (fn_803F0864(hn) != 0) {"])
ALTS["h"] = ("/* Recomputes the timing object", ["""static inline s32 *SfdHnTm(SfdHn *hn) {
    return &hn->f_3554;
}

static inline SfdStm *SfdHnStm(SfdHn *hn) {
    return hn->stm;
}

/* Recomputes the timing object"""])
