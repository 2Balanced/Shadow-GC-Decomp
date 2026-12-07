import itertools
SCORE = ["fn_803FBE08"]
OLD_HEAD = """static inline void TimeInfoUpdate(SfdHn *hn, SfdTimeInfo *ti, s32 *cfg) {
    s32 chg;
    s32 base;
    s32 v;
    s32 t;

    if (fn_803F0864(hn) != 0) {"""
OLD_USE = "        if (cfg[1] == -3) {"
OLD_CALLER = """    fn_803FBB88(hn);
    p = &hn->tinfo;
    ti = *p++;
    TimeInfoUpdate(hn, ti, (s32 *)p);"""
OLD_CDECL = """void fn_803FBE08(SfdHn *hn) {
    SfdTimeInfo **p;
    SfdTimeInfo *ti;
"""
DECL = {"chg": "    s32 chg;\n", "base": "    s32 base;\n", "v": "    s32 v;\n", "t": "    s32 t;\n",
        "p": "    SfdTimeInfo **p;\n", "ti": "    SfdTimeInfo *ti;\n"}
REPL = {"base": []}
rest = ["chg", "base", "v", "t"]
for order in itertools.permutations(["p", "ti", "chg", "base", "v", "t"]):
    if [x for x in order if x in rest] != rest:
        continue
    name = "o_" + "_".join(order)
    REPL[name] = [
        (OLD_HEAD, "static inline void TimeInfoUpdate(SfdHn *hn) {\n" + "".join(DECL[x] for x in order) +
         "\n    p = &hn->tinfo;\n    ti = *p++;\n    if (fn_803F0864(hn) != 0) {"),
        (OLD_USE, "        if (((s32 *)p)[1] == -3) {"),
        (OLD_CALLER, "    fn_803FBB88(hn);\n    TimeInfoUpdate(hn);"),
        (OLD_CDECL, "void fn_803FBE08(SfdHn *hn) {\n"),
    ]
