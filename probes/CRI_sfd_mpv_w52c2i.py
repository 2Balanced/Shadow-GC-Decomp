SCORE = ["fn_803F4D04"]
REPL = {}
T0 = """    SfdMpvWork *w = hn->work;
    s32 t;
    s32 arg;
    s32 a;
    s32 b;
    SfdMpvTm *tm = &hn->tm;
    if (hn->tm.tc118.valid == 0) {"""
REPL["s1"] = [(T0, T0.replace("if (hn->tm.tc118.valid == 0)", "if (tm->tc118.valid == 0)"))]
REPL["s2"] = [(T0, """    SfdMpvWork *w = hn->work;
    s32 t;
    s32 arg;
    s32 a;
    s32 b;
    SfdMpvTm *tm;
    if ((tm = &hn->tm, hn->tm.tc118.valid == 0)) {""")]
REPL["s3"] = [(T0, """    SfdMpvWork *w;
    s32 t;
    s32 arg;
    s32 a;
    s32 b;
    SfdMpvTm *tm = &hn->tm;
    w = hn->work;
    if (hn->tm.tc118.valid == 0) {""")]
REPL["s4"] = [(T0, """    s32 t;
    s32 arg;
    s32 a;
    s32 b;
    SfdMpvTm *tm = &hn->tm;
    SfdMpvWork *w = hn->work;
    if (hn->tm.tc118.valid == 0) {""")]
REPL["s5"] = [(T0, """    SfdMpvWork *w = hn->work;
    s32 t;
    s32 arg;
    s32 a;
    s32 b;
    SfdMpvTm *tm = &hn->tm;
    if (hn->tm.tc118.valid != 0) {
        t = tm->x164 + (tm->tcC0.x24 - tm->tc118.x24);
    } else {
        t = 0;
    }
    if (0) {""")]
