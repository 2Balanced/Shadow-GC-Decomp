SCORE = ["fn_803FBE08"]
OLD_SIG = "static inline void TimeInfoUpdate(SfdHn *hn, SfdTimeInfo *ti, s32 *cfg) {"
OLD_USE = "        if (cfg[1] == -3) {"
OLD_CALL = "    TimeInfoUpdate(hn, hn->tinfo, &hn->f_3554);"
REPL = {"base": []}
for n in (1, 2, 3, 4):
    td = "typedef struct { s32 w[%d]; } PtsCfgV%d;\n" % (n + 1 if n < 4 else n, n)
    REPL["byval%d" % n] = [
        (OLD_SIG, td + "static inline void TimeInfoUpdate(SfdHn *hn, SfdTimeInfo *ti, PtsCfgV%d cfg) {" % n),
        (OLD_USE, "        if (cfg.w[1] == -3) {"),
        (OLD_CALL, "    TimeInfoUpdate(hn, hn->tinfo, *(PtsCfgV%d *)&hn->f_3554);" % n),
    ]
# struct by value of the whole 0x3550 block, read field 2
td = "typedef struct { SfdTimeInfo *ti; s32 a; s32 mode; s32 b; } PtsTm;\n"
REPL["byvalTm"] = [
    (OLD_SIG, td + "static inline void TimeInfoUpdate(SfdHn *hn, SfdTimeInfo *ti, PtsTm cfg) {"),
    (OLD_USE, "        if (cfg.mode == -3) {"),
    (OLD_CALL, "    TimeInfoUpdate(hn, hn->tinfo, *(PtsTm *)&hn->tinfo);"),
]
# const struct reference via pointer-to-struct by value of sub at 3554
td = "typedef struct { s32 a; s32 mode; s32 b; } PtsSub;\n"
REPL["byvalSub"] = [
    (OLD_SIG, td + "static inline void TimeInfoUpdate(SfdHn *hn, SfdTimeInfo *ti, PtsSub cfg) {"),
    (OLD_USE, "        if (cfg.mode == -3) {"),
    (OLD_CALL, "    TimeInfoUpdate(hn, hn->tinfo, *(PtsSub *)&hn->f_3554);"),
]
REPL["byvalSubLocal"] = [
    (OLD_SIG, td + "static inline void TimeInfoUpdate(SfdHn *hn, SfdTimeInfo *ti, PtsSub cfg) {"),
    (OLD_USE, "        if (cfg.mode == -3) {"),
    (OLD_CALL, "    PtsSub *sp = (PtsSub *)&hn->f_3554;\n    TimeInfoUpdate(hn, hn->tinfo, *sp);"),
]
