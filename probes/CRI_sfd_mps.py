A = """    if (SfdMpsChkSize(sizeof(SfdMpsWork)) != 0) {"""
SCORE = ["fn_803F344C"]
REPL = {
    "local": [(A, """    s32 size = sizeof(SfdMpsWork);
    if (SfdMpsChkSize(size) != 0) {""")],
    "direct": [(A, """    s32 err;
    if (sizeof(SfdMpsWork) > 0x200) {
        err = fn_803F1478(NULL, 0xFF000D0C);
    } else {
        err = 0;
    }
    if (err != 0) {""")],
    "localdirect": [(A, """    s32 err;
    s32 size = sizeof(SfdMpsWork);
    if (size > 0x200) {
        err = fn_803F1478(NULL, 0xFF000D0C);
    } else {
        err = 0;
    }
    if (err != 0) {""")],
    "u32": [("static inline s32 SfdMpsChkSize(s32 size)", "static inline s32 SfdMpsChkSize(u32 size)")],
}
