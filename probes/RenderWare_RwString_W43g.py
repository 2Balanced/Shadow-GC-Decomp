# Wave 43: _rwStringStreamFindAndRead (fn_80483060): the readers as static functions that automatic
# inlining expands (no `inline`), with the count forms of the string reader.
SCORE = ["fn_80483060"]
OLD1 = "        count = (length > 64) ? 64 : length;"
NEW1 = "        count = 64;\n        if (length <= 64) {\n            count = length;\n        }"
DECL1_OLD = "    char buffer[64];\n    u32 count;\n    char *out;\n"
DECL1_NEW = "    char buffer[64];\n    char *out;\n    u32 count;\n"
SI = "static inline char *StringStreamRead("
UI = "static inline char *UnicodeStringStreamRead("
REPL = {}
for s in ("si", "s"):
    for u in ("ui", "u"):
        for form in ("asis", "doc"):
            rep = []
            if s == "s":
                rep.append((SI, "static char *StringStreamRead("))
            if u == "u":
                rep.append((UI, "static char *UnicodeStringStreamRead("))
            if form == "doc":
                rep += [(OLD1, NEW1), (DECL1_OLD, DECL1_NEW)]
            REPL["%s_%s_%s" % (s, u, form)] = rep
