"""Wave 57 (R3): fn_80476510: the count as a LATER web of its variable (wave 56 R2: later webs are
numbered above the declared locals, below the inline expansions' locals = the frontend slot colsim
asks for), with a first web that survives: the nodes test reading numSegment into count."""
SCORE = ["fn_80476510"]
N = """            if (path->numSegment == -1) {
                nodes = (Rt2dPathNode *)fn_8047DFAC(path->segments);
            } else {
                nodes = (Rt2dPathNode *)path->segments;
            }
            count = path->numSegment;
"""
E = "    if (path != 0 && path->numSegment != -1) {\n"
REPL = {
    "n1": [(N, N.replace("            if (path->numSegment == -1) {\n", "            count = path->numSegment;\n            if (count == -1) {\n"))],
    "e1": [(E, "    if (path != 0 && (count = path->numSegment) != -1) {\n")],
    "n1e1": [(N, N.replace("            if (path->numSegment == -1) {\n", "            count = path->numSegment;\n            if (count == -1) {\n")),
             (E, "    if (path != 0 && (count = path->numSegment) != -1) {\n")],
}
# count must be visible to the entry test: move its declaration to function scope for e1 variants
D = """    Rt2dPath *result = path;

    if (path != 0"""
DECL = """        RwSList *list;
        s32 count;
        Rt2dPathNode *nodes;
"""
for k in ("e1", "n1e1"):
    REPL[k] = REPL[k] + [(DECL, "        RwSList *list;\n        Rt2dPathNode *nodes;\n"), (D, "    Rt2dPath *result = path;\n    s32 count;\n\n    if (path != 0")]
