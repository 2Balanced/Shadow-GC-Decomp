"""Wave 54 (agent G4): fn_80024AC8 frame order: s/t declared late, the result iterator's
constructor as a temporary (fn_8001EDFC through an inline constructor)."""
SCORE = ["fn_80024AC8"]
ST = [("""    float s;
    float t;

    e1.x""", """
    e1.x"""), ("""    fn_80020F48(&e1, &e2, &q, &normal, &s, &t);""", """    float s;
    float t;
    fn_80020F48(&e1, &e2, &q, &normal, &s, &t);""")]
CT = [("""    UnkResultIter_8001EDFC() : m_node(0) {}
""", """    UnkResultIter_8001EDFC() : m_node(0) {}
    inline UnkResultIter_8001EDFC(CollisionResult *node);
"""), ("""ResultIter fn_80027374(ResultIter *it, int);""", """ResultIter fn_80027374(ResultIter *it, int);
}
inline UnkResultIter_8001EDFC::UnkResultIter_8001EDFC(CollisionResult *node) {
    fn_8001EDFC(this, node);
}
extern "C" {"""), ("""        UnkResultIterStorage_8001EDFC first;
        fn_8001EDFC(reinterpret_cast<ResultIter *>(&first), fn_8001EE04(results));
        for (it = reinterpret_cast<ResultIter &>(first);""", """        for (it = ResultIter(fn_8001EE04(results));""")]
REPL = {"cur": [], "st": ST, "ct": CT, "stct": ST + CT}
