SCORE = ["fn_803F1CB0"]
DW = "    SfdMpsWork *w;\n    void *mps;\n    SfdMpsSys sys;"
DW2 = "    void *mps;\n    SfdMpsWork *w;\n    SfdMpsSys sys;"
T0 = """    info = SfdMpsFrmInfo(hn);
    if (info != NULL) {
        w = hn->work;
        if (w->x18"""
GW = "static inline SfdMpsWork *SfdMpsWorkOf(SfdMpsHn *hn) {\n    return hn->work;\n}\n\nstatic inline void SfdMpsRate("
REPL = {}
REPL["h1"] = [(DW, DW2)]
REPL["h2"] = [(DW, DW2), (T0, T0.replace("        w = hn->work;", "        w = SfdMpsWorkOf(hn);")), ("static inline void SfdMpsRate(", GW)]
REPL["h3"] = [(DW, DW2), (T0, """    info = SfdMpsFrmInfo(hn);
    if (info != NULL) {
        SfdMpsWork *w = hn->work;
        if (w->x18""")]
REPL["h4"] = [(T0, T0.replace("        w = hn->work;", "        w = SfdMpsWorkOf(hn);")), ("static inline void SfdMpsRate(", GW)]
