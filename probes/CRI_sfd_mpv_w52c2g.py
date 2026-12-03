SCORE = ["fn_803F4D04"]
REPL = {}
T0 = """    SfdMpvTm *tm = &hn->tm;
    SfdMpvWork *w = hn->work;
    s32 t;
    s32 arg;
    s32 a;
    s32 b;
    if (hn->tm.tc118.valid == 0) {"""
REPL["t1"] = [(T0, """    SfdMpvTm *tm;
    SfdMpvWork *w = hn->work;
    s32 t;
    s32 arg;
    s32 a;
    s32 b;
    tm = &hn->tm;
    if (hn->tm.tc118.valid == 0) {""")]
REPL["t2"] = [(T0, """    SfdMpvWork *w = hn->work;
    s32 t;
    s32 arg;
    s32 a;
    s32 b;
    SfdMpvTm *tm = &hn->tm;
    if (hn->tm.tc118.valid == 0) {""")]
REPL["t3"] = [(T0, """    SfdMpvWork *w;
    s32 t;
    s32 arg;
    s32 a;
    s32 b;
    SfdMpvTm *tm;
    tm = &hn->tm;
    w = hn->work;
    if (hn->tm.tc118.valid == 0) {""")]
REPL["t4"] = [(T0, """    SfdMpvWork *w = hn->work;
    s32 arg;
    s32 t;
    s32 a;
    s32 b;
    SfdMpvTm *tm = &hn->tm;
    if (hn->tm.tc118.valid == 0) {""")]
REPL["t5"] = [(T0, """    s32 a;
    s32 b;
    SfdMpvWork *w = hn->work;
    s32 t;
    s32 arg;
    SfdMpvTm *tm = &hn->tm;
    if (hn->tm.tc118.valid == 0) {""")]
