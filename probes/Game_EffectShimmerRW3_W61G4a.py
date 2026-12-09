"""Wave 61 (agent G4): EffectShimmerRW3::vf_0x10 (Draw), relative to src as merged at wave 61's start
(98 rows, 914 instructions, 12 register-blind; Draw's @N gaps retail's up to the first conversion
double; after it 2 names more between the doubles and 5 fewer after them than retail).
(3) uRange as the copied result of a one-line inline (W60G4e inl_span: every saved float retail's,
92 rows, but +4 names inside Draw) with names given back by `while` loops in place of `for` (each
`for` makes one label more than a `while`, wave 58)."""

SCORE = ["vf_0x10__Q36Effect3RW316EffectShimmerRW3Fv"]

MR = "static inline RwRaster *ManagerRaster(EffectManagerRW3 *manager) {\n"
SPAN = "static inline float Span(float a, float b) {\n    return b - a;\n}\n\n"
UR = "    uRange = u[1] - u[0];\n"
ROWH = ("        for (row = 0; row < m_counts[1]; row++) {\n"
        "            for (col = 0; col < m_counts[0] + 1; col++) {\n")
ROWW = ("        row = 0;\n        while (row < m_counts[1]) {\n"
        "            col = 0;\n            while (col < m_counts[0] + 1) {\n")
ROWR = ("        row = 0;\n        while (row < m_counts[1]) {\n"
        "            for (col = 0; col < m_counts[0] + 1; col++) {\n")
COLW = ("        for (row = 0; row < m_counts[1]; row++) {\n"
        "            col = 0;\n            while (col < m_counts[0] + 1) {\n")
T0 = "                }\n            }\n        }\n        break;\n    }\n    case 1: {"
T1 = "                }\n            }\n        }\n        if (ended) {"
def tails(t, col, row):
    return t.replace("                }\n            }\n        }\n",
                     "                }\n" + ("                col++;\n" if col else "") + "            }\n" +
                     ("            row++;\n" if row else "") + "        }\n")
WH4 = [(ROWH, ROWW), (ROWH, ROWW), (T0, tails(T0, 1, 1)), (T1, tails(T1, 1, 1))]
WHR = [(ROWH, ROWR), (ROWH, ROWR), (T0, tails(T0, 0, 1)), (T1, tails(T1, 0, 1))]
WHC = [(ROWH, COLW), (ROWH, COLW), (T0, tails(T0, 1, 0)), (T1, tails(T1, 1, 0))]
SPANR = [(MR, SPAN + MR), (UR, "    uRange = Span(u[0], u[1]);\n")]
REPL = {
    "cur": [],
    "span": SPANR,
    "wh4": WH4,
    "whr": WHR,
    "whc": WHC,
    "span_wh4": SPANR + WH4,
}

# Results (rows; @N as Draw's parse gap = cast strings -> RTTI names, retail 117, and optimizer gap
# = RTTI names -> first constant, retail 208; the file's head is 25 names short of retail):
#   cur 98 (117/208), span 92 (117/212; +3 at the file head), wh4 98 (113/204), whr and whc 98
#   (115/206), span_wh4 92 (113/208). So each `for` -> `while` takes one name from each gap; the
#   span's 4 are optimizer names. Needed: 4 parse-only names with the code unchanged.
HEAD = ("    if (!(m_flags & 1) || (m_flags & 8) || m_points == 0 || m_vertices == 0) {\n"
        "        return;\n    }\n    EffectSystemRW3 *system")
HEAD4 = ("    if (!(m_flags & 1)) {\n        return;\n    }\n    if (m_flags & 8) {\n        return;\n    }\n"
         "    if (m_points == 0) {\n        return;\n    }\n    if (m_vertices == 0) {\n        return;\n    }\n"
         "    EffectSystemRW3 *system")
CONT = "                    if (row != 0 && col == 0 && i == 0) {\n                        continue;\n                    }\n"
CONTN = ("                    if (row != 0) {\n                        if (col == 0) {\n"
         "                            if (i == 0) {\n                                continue;\n"
         "                            }\n                        }\n                    }\n")
B = SPANR + WH4
REPL.update({
    "b_or4": B + [(HEAD, HEAD4)],
    "b_and0": B + [(CONT, CONTN)],
    "b_and01": B + [(CONT, CONTN), (CONT, CONTN)],
    "b_or4_and01": B + [(HEAD, HEAD4), (CONT, CONTN), (CONT, CONTN)],
})

# b_or4 94 (913 instructions; its names fall before the casts), b_and0 92 (115/210: a 3-term && as
# nested ifs is +2/+2), b_and01 92 (117/212), b_or4_and01 94. Name vectors of single changes
# relative to src (parse, optimizer):
COLIF = ("                int column;\n                if (row % 2 != 0) {\n"
         "                    column = m_counts[0] - col;\n                } else {\n"
         "                    column = col;\n                }\n")
COLT = "                int column = row % 2 != 0 ? m_counts[0] - col : col;\n"
SIZE = "    int size = rect.w > rect.h ? rect.w : rect.h;\n"
SIZEIF = "    int size;\n    if (rect.w > rect.h) {\n        size = rect.w;\n    } else {\n        size = rect.h;\n    }\n"
QW = ("    int q = 0;\n    while (q < 4) {\n", "    int q = 0;\n    for (; q < 4;) {\n")
ROW0 = "        for (row = 0; row < m_counts[1]; row++) {\n"
REPL.update({
    "c_ct0": [(COLIF, COLT)],
    "c_sizeif": [(SIZE, SIZEIF)],
    "c_qfor": [QW],
    "c_rowfi": [(ROW0, "        row = 0;\n        for (; row < m_counts[1]; row++) {\n")],
})

# c_ct0 98 (-3/0), c_sizeif 98 (+3/0), c_qfor 98 (+1/+1), c_rowfi 98 (0/0). Looking for a (+1, 0):
QSW = "        case 3:\n            index = m_pointCount - 1;\n            break;\n        }\n"
MSW = "        if (ended) {\n            m_flags &= ~1;\n            return;\n        }\n        break;\n    }\n    }\n"
REPL.update({
    "c_sizeif2": [(SIZE, "    int size = rect.h;\n    if (rect.w > rect.h) {\n        size = rect.w;\n    }\n")],
    "c_qdef": [(QSW, QSW.replace("        }\n", "        default:\n            break;\n        }\n"))],
    "c_mdef": [(MSW, MSW.replace("    }\n    }\n", "    }\n    default:\n        break;\n    }\n"))],
    "c_endif": [(MSW, "        if (ended) {\n            m_flags &= ~1;\n            return;\n        } else {\n"
                      "            break;\n        }\n    }\n    }\n")],
})

# c_sizeif2 199 (915; +2/-1), c_qdef, c_mdef (a default: in either switch) and c_endif (an else
# round the break) 98 (+1/+1 each). Every change so far moves parse - optimizer by a multiple of 3,
# the span by -4: so the span cannot be balanced with them. An inline costing 3 optimizer names
# could (with c_sizeif and three whiles). Inline signatures for uRange:
def inl(defn, call):
    return [(MR, defn + MR), (UR, "    uRange = " + call + ";\n")]
REPL.update({
    "i_ref": inl("static inline float Span(const float &a, const float &b) {\n    return b - a;\n}\n\n",
                 "Span(u[0], u[1])"),
    "i_arr": inl("static inline float Span(const float (&p)[2]) {\n    return p[1] - p[0];\n}\n\n", "Span(u)"),
    "i_sub": inl("static inline float Sub(float a, float b) {\n    return a - b;\n}\n\n", "Sub(u[1], u[0])"),
    "i_ptr1": inl("static inline float Span(const float *p) {\n    return p[1] - *p;\n}\n\n", "Span(&u[0])"),
})
