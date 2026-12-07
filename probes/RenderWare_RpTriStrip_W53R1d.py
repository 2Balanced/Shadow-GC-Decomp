"""Wave 53 (R1): fn_8045D3A8: colsim wants the strip numbered after the /3 constant (v87): the strip
as a one-expression inline's result (RpCollision's axis lever, wave 53)."""
SCORE = ["fn_8045D3A8"]
SIG = "u32 fn_8045D3A8(TriStripList *strip, TriStripEdge *edge,"
ANCH = "/* Walks from an edge across free triangles,"
D = "    u32 count = 0;\n    TriStripEdge *alternate = NULL;\n"
I1 = "static inline TriStripList *TriStripListOf(TriStripList *list) {\n    return list;\n}\n\n"
I2 = "static inline TriStripList *TriStripListOf(void *list) {\n    return (TriStripList *)list;\n}\n\n"
I3 = "static inline TriStripList *TriStripListOf(TriStripList *list) {\n    TriStripList *l = list;\n    return l;\n}\n\n"
REPL = {}
for k, inl in (("i1", I1), ("i2", I2), ("i3", I3)):
    REPL[k + "_top"] = [(ANCH, inl + ANCH), (SIG, SIG.replace("*strip,", "*list,")), (D, "    TriStripList *strip = TriStripListOf(list);\n" + D)]
    REPL[k + "_mid"] = [(ANCH, inl + ANCH), (SIG, SIG.replace("*strip,", "*list,")), (D, "    u32 count = 0;\n    TriStripList *strip = TriStripListOf(list);\n    TriStripEdge *alternate = NULL;\n")]
    REPL[k + "_end"] = [(ANCH, inl + ANCH), (SIG, SIG.replace("*strip,", "*list,")), (D, D + "    TriStripList *strip = TriStripListOf(list);\n")]
