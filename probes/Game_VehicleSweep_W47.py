"""Wave 47 (g3): fn_801BFFD8. Trace: self (&filter) has 4 coalesced call-result copies as neighbours
(the hits result, the two hit-info results, the hit point) and reaches 28 only after the object and
the node are pushed; retail pushes self first. These try to shorten self's range."""
SCORE = ["fn_801BFFD8"]
A = "    hit = false;\n    self = &filter;\n    do {\n        again = false;\n"
REPL = {
    "self_top": [(A, "    hit = false;\n    do {\n        self = &filter;\n        again = false;\n")],
    "self_after_again": [(A, "    hit = false;\n    do {\n        again = false;\n        self = &filter;\n")],
    "self_before_call": [(A, "    hit = false;\n    do {\n        again = false;\n"),
                         ("        hits = fn_80021934(", "        self = &filter;\n        hits = fn_80021934(")],
}
for k in list(REPL):
    REPL[k + "_nlast"] = REPL[k] + [("    const UnkSweepFilter_801BFF9C *self;\n    UnkColliContactNode_800587A0 *node;\n    void *object;\n",
                                       "    UnkColliContactNode_800587A0 *node;\n    void *object;\n    const UnkSweepFilter_801BFF9C *self;\n")]
